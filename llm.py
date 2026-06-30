import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
print("Loaded API Key:", api_key)

# Configure Gemini
genai.configure(api_key=api_key)

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_answer(question, context):

    prompt = f"""
You are a legal document assistant.

Answer ONLY using the context below.

If the answer is not found in the context, reply:
"I could not find this information in the uploaded documents."

Context:
{context}

Question:
{question}
"""

    response = model.generate_content(prompt)

    return response.text