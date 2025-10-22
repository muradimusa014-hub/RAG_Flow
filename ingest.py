# src/ingest.py
import os
from config import ASTRA_DB_API_ENDPOINT, ASTRA_DB_APPLICATION_TOKEN, ASTRA_DB_KEYSPACE, DATA_DIR, CHUNK_SIZE, CHUNK_OVERLAP
from utils import load_pdf_text, split_text_to_chunks
from langchain_astradb import AstraDBVectorStore
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
import glob

def ingest_documents():
    """Reads all PDF files in data/, splits them, embeds, and saves to Astra DB"""
    files = glob.glob(os.path.join(DATA_DIR, "*.pdf"))
    if not files:
        print("⚠️ No PDF files found in /data folder.")
        return

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    vector_store = AstraDBVectorStore(
        collection_name="rag_project_collection",
        embedding=embeddings,
        api_endpoint=ASTRA_DB_API_ENDPOINT,
        token=ASTRA_DB_APPLICATION_TOKEN,
        namespace=ASTRA_DB_KEYSPACE,
    )

    for file in files:
        print(f"📘 Processing {os.path.basename(file)} ...")
        pages = load_pdf_text(file)
        docs = []

        for page_num, page_text in pages:
            chunks = split_text_to_chunks(page_text, CHUNK_SIZE, CHUNK_OVERLAP)
            for i, chunk in enumerate(chunks):
                docs.append(Document(page_content=chunk, metadata={
                    "source": os.path.basename(file),
                    "page": page_num,
                    "chunk": i
                }))

        vector_store.add_documents(docs)
        print(f"✅ Ingested {len(docs)} chunks from {os.path.basename(file)}")

    print("\n🎉 All documents ingested successfully into Astra DB!")

if __name__ == "__main__":
    ingest_documents()
