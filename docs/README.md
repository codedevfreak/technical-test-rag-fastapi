# Technical Test — Lightweight RAG System (FastAPI + Vector Store + Workflow)

## Overview
This project implements a minimal Retrieval-Augmented Generation (RAG) pipeline with:
- Fallback vector store implemented fully in memory
- Fallback workflow engine replacing LangGraph
- FastAPI microservice
- Embedding simulator
- Unit testing
- Documentation and architecture diagrams

The project is designed to run **fully offline**, with **zero third-party services**.

---

## How to Run (Windows + VS Code)

### 1. Create virtual environment
python -m venv .venv

### 2. Activate
.\.venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run API server
uvicorn main:app --reload

### 5. Open Swagger docs
http://127.0.0.1:9000/docs

---

## API Endpoints

### GET /health
Returns simple health JSON.

### POST /ingest
Stores content into vector database.

{
  "content": "your text"
}

### POST /query
Runs vector search + workflow:

{
  "query": "your question"
}

---

## Running Tests
python -m pytest -q

Expected output:
2 passed

---

## Project Structure
(daftar lengkap seperti struktur utama)

---

## Status
All steps finished and working offline.
