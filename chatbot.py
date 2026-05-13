import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from vector_memory import search_memory

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant"
)

def generate_response(user_query):

    docs = search_memory(user_query)

    context = "\n".join([
        doc.page_content for doc in docs
    ])

    prompt = f"""
You are a company AI support assistant.

Answer ONLY from the provided context.
If answer is not available in context, say:
'I could not find this information in company documents.'

Context:
{context}

User Question:
{user_query}
"""

    response = llm.invoke(prompt)

    return response.content