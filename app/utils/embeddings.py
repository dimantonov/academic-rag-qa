import requests
from app.config import OLLAMA_URL, EMBED_MODEL

def get_embedding(text):
    r = requests.post(f"{OLLAMA_URL}/api/embeddings", json={"model": EMBED_MODEL, "prompt": text}, timeout=60)
    r.raise_for_status()
    return r.json()["embedding"]
