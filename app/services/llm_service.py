import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def generate_ai_answer(question: str, document_text: str) -> str:
    prompt = f"""
You are an enterprise document assistant.

Use the following document content to answer the user's question.

Document:
{document_text}

Question:
{question}

Answer clearly and only from the document.
"""

    response = model.generate_content(prompt)
    return response.text