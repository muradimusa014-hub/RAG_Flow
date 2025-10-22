python - <<EOF
from dotenv import load_dotenv
import os
load_dotenv()
print("Astra ID:", os.getenv("ASTRA_DB_ID"))
print("Region:", os.getenv("ASTRA_DB_REGION"))
print("Keyspace:", os.getenv("ASTRA_DB_KEYSPACE"))
print("Token starts with 'AstraCS:' ->", os.getenv("ASTRA_DB_APPLICATION_TOKEN").startswith("AstraCS:"))
EOF
