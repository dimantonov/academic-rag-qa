import chromadb
from app.config import CHROMA_PATH

_client = chromadb.PersistentClient(path=CHROMA_PATH)
_collection = _client.get_or_create_collection("documents")

def add_chunks(chunks, embeddings, source):
    _collection.add(
        documents=chunks,
        embeddings=embeddings,
        metadatas=[{"source": source} for _ in chunks],
        ids=[f"{source}-{i}" for i in range(len(chunks))],
    )

def query_chunks(query_embedding, n_results=4):
    return _collection.query(query_embeddings=[query_embedding], n_results=n_results)
