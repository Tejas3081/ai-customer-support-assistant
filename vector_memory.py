from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
#from langchain.schema import Document
from langchain_core.documents import Document


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    Document(page_content="""
Password reset steps:
1. Open settings
2. Go to security
3. Click reset password
4. Verify OTP
5. Set new password
"""),

    Document(page_content="""
Support timing:
Monday to Friday
9 AM to 6 PM
""")
]

memory_db = FAISS.from_documents(
    documents,
    embedding_model
)

def search_memory(query):
    docs = memory_db.similarity_search(query, k=2)
    return docs