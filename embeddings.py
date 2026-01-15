# embeddings.py
import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DB_PATH = "vector_db"

def load_vectorstore():
    if not os.path.exists(os.path.join(DB_PATH, "index.faiss")):
        raise RuntimeError(
            "Vector DB not found. Run ingest.py first."
        )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
