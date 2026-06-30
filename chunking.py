from read_pdf import read_documents
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Read all PDFs
documents = read_documents()

# Create splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

all_chunks = []

# Loop through every document
for filename, text in documents.items():

    chunks = text_splitter.split_text(text)

    print(f"\n{filename}")
    print(f"Created {len(chunks)} chunks")

    for i, chunk in enumerate(chunks):

        chunk_data = {
            "document": filename,
            "chunk_id": i + 1,
            "text": chunk
        }

        all_chunks.append(chunk_data)

# Print summary
print("\n--------------------------")
print(f"Total Chunks: {len(all_chunks)}")

# Show first chunk
print("\nExample Chunk")
print("--------------------------")

import json

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, indent=4, ensure_ascii=False)

print("Chunks saved successfully!")


print(all_chunks[0]["text"])