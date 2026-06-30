import json
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Read chunks.json
with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# Generate embedding for every chunk
for chunk in chunks:

    embedding = model.encode(chunk["text"])

    # Store embedding inside the dictionary
    chunk["embedding"] = embedding.tolist()

print(f"Generated embeddings for {len(chunks)} chunks.")

# Save to a new file
with open("embedded_chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=4)

print("Embeddings saved to embedded_chunks.json")