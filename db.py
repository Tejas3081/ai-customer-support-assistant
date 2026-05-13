from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["support_ai"]
collection = db["chat_history"]

def save_chat(user_message, ai_response):
    collection.insert_one({
        "user": user_message,
        "assistant": ai_response
    })
