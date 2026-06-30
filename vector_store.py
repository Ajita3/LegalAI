import json
import chromadb
from chromadb.config import Settings

# Create a ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get a collection
collection = client.get_or_create_collection(name="legal_documents")

# Load embedded chunks
with open("embedded_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Add each chunk to ChromaDB
for chunk in chunks:

    collection.add(
        ids=[f"{chunk['document']}_{chunk['chunk_id']}"],

        documents=[chunk["text"]],

        embeddings=[chunk["embedding"]],

        metadatas=[{
            "document": chunk["document"],
            "chunk_id": chunk["chunk_id"]
        }]
    )

print("Embeddings stored successfully!")