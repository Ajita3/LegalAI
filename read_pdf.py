import fitz
import os

def read_documents(folder_path="documents"):
    documents = {}

    for filename in os.listdir(folder_path):

        if filename.endswith(".pdf"):

            file_path = os.path.join(folder_path, filename)

            pdf = fitz.open(file_path)

            text = ""

            for page in pdf:
                text += page.get_text()

            pdf.close()

            documents[filename] = text

    return documents


if __name__ == "__main__":

    docs = read_documents()

    print(f"Total Documents: {len(docs)}")

    for filename, text in docs.items():

        print(f"\n{filename}")

        print(text[:500])