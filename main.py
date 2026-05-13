from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import generate_response
from db import save_chat

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):
    response = generate_response(request.message)

    save_chat(request.message, response)

    return {
        "response": response
    }
