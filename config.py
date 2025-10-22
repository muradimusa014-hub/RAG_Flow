# config.py
import os
from dotenv import load_dotenv
from pathlib import Path

# --- Force-load the .env file from this folder ---
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

# --- Load credentials from environment variables ---

# Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Astra DB credentials
ASTRA_DB_ID = os.getenv("ASTRA_DB_ID")
ASTRA_DB_REGION = os.getenv("ASTRA_DB_REGION")
ASTRA_DB_KEYSPACE = os.getenv("ASTRA_DB_KEYSPACE")
ASTRA_DB_APPLICATION_TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
