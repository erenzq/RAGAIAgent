# RAG PDF Question Answering System

A simple Retrieval-Augmented Generation (RAG) application for chatting with PDF documents.

This project allows users to:

- Upload PDF files
- Convert PDFs into vector embeddings
- Store embeddings in Qdrant
- Search relevant document chunks
- Ask AI questions about uploaded PDFs
- Generate context-aware answers using an LLM

---

# Credits

This project is based on a tutorial by Tech With Tim

All credits for the original tutorial and idea go to him.

YouTube:
https://www.youtube.com/@TechWithTim

---

# How It Works

The application uses a Retrieval-Augmented Generation (RAG) pipeline.

## 1. PDF Ingestion

The ingestion function:

- Loads a PDF
- Splits the PDF into smaller text chunks
- Generates embeddings for each chunk
- Stores vectors inside Qdrant

Event:
```text
rag/ingest_pdf
```

---

## 2. PDF Question Answering

The query function:

- Takes a user question
- Creates an embedding of the question
- Searches similar vectors in Qdrant
- Retrieves the most relevant chunks
- Sends the context to the LLM
- Returns an AI-generated answer

Event:
```text
rag/query_pdf_ai
```

---

# Tech Stack

- FastAPI
- Inngest
- Qdrant
- Streamlit
- OpenAI SDK
- LlamaIndex
- Docker

---

# Requirements

Install:

- Python 3.11+
- Docker Desktop
- Node.js + npm

---

# Installation

## 1. Clone the Repository

```bash
git clone <your-repo-url>
cd <your-project-folder>
```

---

## 2. Install Python Dependencies

Using `uv`:

```bash
uv sync
```
---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
NEBIUS_API_KEY=your_nebius_api_key_here
```

IMPORTANT:

You MUST add your own `NEBIUS_API_KEY` inside the `.env` file before starting the application.

Without the API key, embeddings and chat completions will not work.

---

# Running the Application

## Step 1 — Start Qdrant


```powershell
docker run -d --name qdrant -p 6333:6333 -v "${PWD}/qdrant_storage:/qdrant/storage" qdrant/qdrant
```

Qdrant runs on:

```text
http://localhost:6333
```

Qdrant Dashboard:

```text
http://localhost:6333/dashboard
```

---

## Step 2 — Start FastAPI Backend

Run:

```bash
uv run fastapi dev
```

Backend URL:

```text
http://127.0.0.1:8000
```

---

## Step 3 — Start Inngest Dev Server

Run:

```bash
npx inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest --no-discovery
```

This connects Inngest to the FastAPI application.

---

## Step 4 — Start Streamlit Frontend

Run:

```bash
uv run streamlit run .\streamlit_app.py
```

---

# Usage

1. Open the Streamlit frontend in your browser
2. Upload a PDF file
3. Wait for ingestion to complete
4. Ask questions about the PDF
5. The AI retrieves relevant document chunks
6. The LLM generates an answer based on the retrieved context

---

# Project Structure

```text
.
├── app.py
├── data_loader.py
├── vector_db.py
├── custom_types.py
├── streamlit_app.py
├── qdrant_storage/
├── .env
└── README.md
```

---

# Models Used

## Embedding Model

```text
Qwen/Qwen3-Embedding-8B
```

Embedding Dimension:

```text
4096
```

---

## Chat Model

```text
openai/gpt-oss-120b
```

---

# Notes

- Qdrant must be running before uploading PDFs
- The embedding dimension must match the Qdrant collection dimension
- Large PDFs may take longer to process
- Streamlit is used only for the frontend UI

---

# License

This project is for educational purposes.

Credits to Tech With Tim for the original tutorial and inspiration.