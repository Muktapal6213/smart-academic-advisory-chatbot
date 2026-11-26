import sqlite3
import json
from pathlib import Path


DB_PATH = Path(__file__).parent.parent / "chat_history.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id TEXT PRIMARY KEY,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT,
            role TEXT,
            content TEXT,
            sources TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id)
            REFERENCES conversations(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message_id INTEGER UNIQUE,
            rating TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (message_id)
            REFERENCES messages(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def create_conversation(conversation_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO conversations (id) VALUES (?)",
        (conversation_id,)
    )

    conn.commit()
    conn.close()


def get_conversations():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, created_at
        FROM conversations
        ORDER BY created_at DESC
    """)

    conversations = cursor.fetchall()

    conn.close()

    return conversations


def save_message(conversation_id, role, content, sources=None):

    conn = get_connection()
    cursor = conn.cursor()

    sources_json = json.dumps(sources or [])

    cursor.execute("""
        INSERT INTO messages
        (conversation_id, role, content, sources)
        VALUES (?, ?, ?, ?)
    """, (
        conversation_id,
        role,
        content,
        sources_json
    ))

    message_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return message_id


def get_messages(conversation_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, role, content, sources
        FROM messages
        WHERE conversation_id = ?
        ORDER BY id
    """, (conversation_id,))

    rows = cursor.fetchall()

    conn.close()

    messages = []

    for message_id, role, content, sources in rows:

        messages.append({
            "id": message_id,
            "role": role,
            "content": content,
            "sources": json.loads(sources) if sources else []
        })

    return messages


def clear_conversation(conversation_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM messages WHERE conversation_id = ?",
        (conversation_id,)
    )

    conn.commit()
    conn.close()


def save_feedback(message_id, rating):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO feedback (message_id, rating)
        VALUES (?, ?)
        ON CONFLICT(message_id)
        DO UPDATE SET rating = excluded.rating
    """, (message_id, rating))

    conn.commit()
    conn.close()


def get_feedback(message_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT rating FROM feedback WHERE message_id = ?",
        (message_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result[0] if result else None