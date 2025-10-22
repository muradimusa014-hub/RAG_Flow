# vector_store.py (Offline version using FAISS)
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

import os

def get_vector_store():
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=model_name)

    vector_dir = "local_vectorstore"

    if not os.path.exists(vector_dir):
        os.makedirs(vector_dir)

    # Create a new FAISS store if none exists
    if not os.path.exists(os.path.join(vector_dir, "index.faiss")):
        print("🧠 Creating new local FAISS vector store...")
        return FAISS.from_texts(["Hello world! This is your RAG Chatbot vector base."], embeddings)
    else:
        print("✅ Loading existing FAISS vector store...")
        return FAISS.load_local(vector_dir, embeddings, allow_dangerous_deserialization=True)
