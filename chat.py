from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_astradb import AstraDBVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Load FAISS vector store
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
import os

# Build a safe, absolute path for the vector database
base_path = os.path.dirname(os.path.abspath(__file__))
index_path = os.path.join(base_path, "local_vectorstore")

# Load your local FAISS database
vector_store = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})

# Load Groq model
llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), model="llama-3.1-8b-instant")

# Prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant. Use the following context to answer the question:

Context:
{context}

Question:
{question}

Answer clearly and concisely and do not by any chance answer out of context.
 If the answer is not in the context, 
        respond with "I'm sorry, I couldn't find that information in the document."
""")

def chat(query):
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    chain_input = {"context": context, "question": query}
    prompt_text = prompt.format(**chain_input)
    response = llm.invoke([HumanMessage(content=prompt_text)])
    print("\n🤖:", response.content)

if __name__ == "__main__":
    while True:
        query = input("\n🧠 Ask me anything about the document (or type 'exit'): ")
        if query.lower() == "exit":
            print("Goodbye 👋")
            break
        chat(query)
