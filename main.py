from fastapi import FastAPI
from pydantic import BaseModel

from retriever import retrieve
from llm import generate_answer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


class Question(BaseModel):
    question: str


@app.post("/ask")
def ask(question: Question):

    results = retrieve(question.question)

    context = "\n\n".join(results["documents"][0])

    answer = generate_answer(question.question, context)

    return {
        "question": question.question,
        "answer": answer,
        "sources": results["metadatas"][0]
    }

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)