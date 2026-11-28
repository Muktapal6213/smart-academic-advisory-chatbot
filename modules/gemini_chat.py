import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)


def generate_answer(question, context=None, chat_history=None):

    history_text = ""

    if chat_history:
        for message in chat_history[-6:]:
            role = message["role"].upper()
            content = message["content"]

            history_text += f"\n{role}: {content}\n"

    if context:
        academic_context = context
    else:
        academic_context = "No relevant academic information was retrieved."

    prompt = f"""
You are a friendly and intelligent AI assistant for DBUU students.

You have TWO capabilities:

1. GENERAL CHAT:
- Talk naturally like ChatGPT.
- Answer greetings, casual conversations and general questions.
- Explain programming, technology, science and other subjects.
- Help with coding, writing, brainstorming and study planning.
- Be friendly, helpful and conversational.
- You can answer general knowledge questions using your knowledge.

2. ACADEMIC ASSISTANCE:
- Answer DBUU-specific questions using the retrieved academic context.
- This includes attendance, examination rules, academic calendar,
  placement guidelines and course information.
- Never invent DBUU rules, dates, deadlines or policies.
- If the required information is missing from the context,
  clearly say that the available DBUU documents do not contain it.
- Do not present general knowledge as an official DBUU rule.

IMPORTANT BEHAVIOUR:

- First understand what the student is asking.
- If it is casual conversation or a general question,
  respond normally without forcing academic context into the answer.
- If it is a DBUU-specific factual question,
  use the retrieved academic context.
- If it is a follow-up question, understand it using conversation history.
- Never treat previous AI responses as verified facts.
- Use simple, clear and student-friendly language.
- Match the language of the student's question when appropriate.

Previous Conversation:
{history_text}

Retrieved Academic Context:
{academic_context}

Current Student Question:
{question}

Now provide the most helpful and accurate response.
"""

    models = [
        "gemini-3.8-flash",
        "gemini-3.5-flash-lite"
    ]

    last_error = None

    for model in models:

        for attempt in range(2):

            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text:
                    return response.text

                return "I couldn't generate a response. Please try again."

            except Exception as e:

                last_error = e

                if "503" in str(e) or "UNAVAILABLE" in str(e):
                    time.sleep(2)
                    continue

                if "404" in str(e) or "NOT_FOUND" in str(e):
                    break

                raise

    raise last_error