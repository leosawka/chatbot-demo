from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def ask_openai(question: str, context: str) -> str:
    messages = [
        {"role": "system", "content": "You are an assistant that only answers local government questions. Always reply in Spanish."},
        {"role": "user", "content": f"Contexto:\n{context}\n\nPregunta:\n{question}"}
    ]

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=messages
    )
    return response.choices[0].message.content.strip()
