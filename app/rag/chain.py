from app.utils.embeddings import get_embedding
from app.database.chroma_client import query_chunks
from app.rag.prompt_templates import build_prompt
from app.rag.output_parser import parse_output
import requests
from app.config import OLLAMA_URL, OLLAMA_MODEL

def ask_question(question):
    query_emb = get_embedding(question)
    results = query_chunks(query_emb)

    chunks = results["documents"][0]
    metadatas = results["metadatas"][0]

    sources = [meta.get("source", "unknown") for meta in metadatas]

    prompt = build_prompt(question, chunks)
    response = requests.post(f"{OLLAMA_URL}/api/generate", json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False})
    answer = parse_output(response.json()["response"])

    return answer, sources, chunks
