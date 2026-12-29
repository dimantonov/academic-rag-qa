# Academic RAG Q&A System

AI agent that answers questions based on a collection of academic research papers (PDFs) provided by the user, using RAG (Retrieval-Augmented Generation) with sourced answers from a local Ollama LLM.

## Stack
- **Backend** — Python Flask
- **Vector database** — ChromaDB (document embeddings)
- **Storage** — MongoDB (query logging) + Mongo Express GUI
- **LLM** — Ollama with a custom Modelfile (academic Q&A system prompt)
- **Validation** — Pydantic request/response models
- **API docs** — Swagger/OpenAPI at `/apidocs`
- **Containerization** — Docker + Docker Compose

## Endpoints
- `POST /papers` — upload multiple PDF papers; text is extracted, chunked, embedded via Ollama and stored in ChromaDB with metadata (document name, chunk ID). Returns success status and document list.
- `POST /query` — ask a natural-language question; input is validated with Pydantic, relevant chunks are retrieved, the LLM answers with citations, and the interaction is logged in MongoDB.
- `GET /health` — service status.

## Run with Docker Compose
```bash
docker compose up --build
# pull models into the ollama container:
docker compose exec ollama ollama pull llama3
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama create academic-qa -f /modelfile/Modelfile
```
API: http://localhost:5000 · Swagger: http://localhost:5000/apidocs · Mongo Express: http://localhost:8081

## Run locally (without Docker)
```bash
ollama pull llama3 && ollama pull nomic-embed-text
pip install -r requirements.txt
python -m app.main
```
MongoDB logging is optional locally — if MongoDB is unreachable, queries still work.

## Author
Dimitri Antonov
