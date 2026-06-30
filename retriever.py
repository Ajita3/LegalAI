import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("legal_documents")


def retrieve(question, top_k=3):

    # Convert question to embedding
    query_embedding = model.encode(question).tolist()

    # Search database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results