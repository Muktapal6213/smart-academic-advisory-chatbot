import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)


def generate_answer(question, context, chat_history=None):

    history_text = ""

    if chat_history:
        for message in chat_history[-6:]:
            role = message["role"].upper()
            content = message["content"]
            history_text += f"\n{role}: {content}\n"

    prompt = f"""
    You are a Smart Academic Advisory Assistant for DBUU students.

    RULES:
    1. Answer factual questions using only retrieved academic context.
    2. Use conversation history only to understand follow-up questions.
    3. Never treat previous AI answers as verified facts.
    4. Never invent university rules or academic information.
    5. If information is unavailable, clearly mention it.

    Previous Conversation:
    {history_text}

    Retrieved Academic Context:
    {context}

    Current Student Question:
    {question}

    Give a clear, simple and accurate answer.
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

                return response.text

            except Exception as e:

                last_error = e

                if "503" in str(e) or "UNAVAILABLE" in str(e):
                    time.sleep(2)
                    continue

                if "404" in str(e) or "NOT_FOUND" in str(e):
                    break

                raise

    raise last_error