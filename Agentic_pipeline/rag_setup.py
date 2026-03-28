import json
import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Initialize ChromaDB
client = chromadb.Client()
collection = client.create_collection(name="sprints")


# Load documents
with open("data/Mintplex-Labs_anything-llm_documents.json") as f:
    docs = json.load(f)

print(f"Loaded {len(docs)} documents")

# Add to vector DB
for i, doc in enumerate(docs[:200]):  # limit for speed
    text = doc.get("text", "")
    
    embedding = model.encode(text).tolist()
    
    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[str(i)]
    )

print("✅ Vector DB created")