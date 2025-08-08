from fastapi import FastAPI, Request
from pydantic import BaseModel
from rag import get_relevant_context
from openai_client import ask_openai
from domain_verifier import is_question_in_domain
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

@app.post("/ask")
async def ask(question: Question):
    if not is_question_in_domain(question.question):
        return{"answer": "La consulta no corresponde a tramites municipales. Por favor, dirigete al area correspondiente o intenta nuevamente con otra pregunta."}

    context = get_relevant_context(question.question)
    if context is None:
        return{"answer": "No tengo informacion suficiente para responder esa consulta. Por favor, contacta con el municipio o intenta nuevamente con otra pregunta."}
    
    answer = ask_openai(question.question, context)
    return {"answer": answer}