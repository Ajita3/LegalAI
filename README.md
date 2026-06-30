# Legal AI Assistant

A Retrieval-Augmented Generation (RAG) based Legal Document Assistant that allows users to ask natural language questions about legal documents such as employment agreements, NDAs, internship agreements, offer letters, and contracts.

The system extracts text from uploaded PDF documents, generates semantic embeddings, stores them in a vector database, retrieves the most relevant document chunks, and uses Google's Gemini LLM to generate context-aware answers.

---

## Features


- Extract text from PDFs using PyMuPDF
- Intelligent document chunking
- Semantic embeddings using Sentence Transformers
- Vector search with ChromaDB
- Context-aware question answering using Google Gemini
- FastAPI REST API
- React + Vite frontend
- Retrieval-Augmented Generation (RAG) pipeline

---

## Tech Stack

### Frontend
- React
- Vite
- JavaScript
- CSS
- Lucide React Icons

### Backend
- Python
- FastAPI
- PyMuPDF
- Sentence Transformers
- ChromaDB
- Google Gemini API

---

## Project Architecture

```
                 PDF Documents
                       │
                       ▼
              Text Extraction
              (PyMuPDF)
                       │
                       ▼
                 Chunking
                       │
                       ▼
          Sentence Embeddings
      (all-MiniLM-L6-v2)
                       │
                       ▼
                ChromaDB
             Vector Database
                       │
         User asks a Question
                       │
                       ▼
              Semantic Search
                       │
                       ▼
            Relevant Chunks
                       │
                       ▼
             Google Gemini LLM
                       │
                       ▼
              Final Answer
```

---

## Project Structure

```
LegalAI/
│
├── frontend/
│
├── main.py
├── llm.py
├── retriever.py
├── vector_store.py
├── embedding.py
├── chunking.py
├── read_pdf.py
│
├── documents/
├── requirements.txt
├── .env.example
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Ajita3/LegalAI.git

cd LegalAI
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
source .venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Create Environment File

Create a file named

```
.env
```

Add your Gemini API Key

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

### Start Backend

```bash
uvicorn main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

### Start Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## Example Questions

- Who owns the intellectual property?
- What are the employee responsibilities?
- What happens if confidentiality is breached?
- Summarize this agreement.
- What is the notice period?



## Future Improvements

- PDF upload directly from frontend
- Chat interface
- Citation highlighting
- Multi-document search
- Conversation memory
- User authentication
- Docker deployment
- Cloud deployment





GitHub:
https://github.com/Ajita3
