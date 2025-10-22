# load_docs.py
import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredWordDocumentLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def load_and_index_docs():
    docs_dir = "docs"
    all_docs = []

    # 1️⃣ Load documents
    for file in os.listdir(docs_dir):
        file_path = os.path.join(docs_dir, file)
        if file.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        elif file.endswith(".txt"):
            loader = TextLoader(file_path, encoding="utf-8")  # ✅ fixes Unicode error
        elif file.endswith(".docx"):
            loader = UnstructuredWordDocumentLoader(file_path)
        else:
            print(f"⚠️ Skipping unsupported file: {file}")
            continue
        all_docs.extend(loader.load())

    print(f"✅ Loaded {len(all_docs)} document chunks")

    # 2️⃣ Split into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(all_docs)
    print(f"🧩 Split into {len(chunks)} chunks")

    # 3️⃣ Create embeddings and FAISS vector store
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(chunks, embeddings)

    # 4️⃣ Save the FAISS index locally
    save_path = os.path.join(os.path.dirname(__file__), "local_vectorstore")
    os.makedirs(save_path, exist_ok=True)
    vector_store.save_local(save_path)

    print(f"📚 Documents added and saved successfully to: {save_path}")

if __name__ == "__main__":
    load_and_index_docs()
