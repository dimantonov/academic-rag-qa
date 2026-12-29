import os, datetime
try:
    from pymongo import MongoClient
    _col = MongoClient(os.environ.get("MONGO_URL", "mongodb://localhost:27017"), serverSelectionTimeoutMS=2000)["rag"]["query_logs"]
except Exception:
    _col = None

def log_query(question, answer, sources, chunks):
    if _col is None:
        return
    try:
        _col.insert_one({"timestamp": datetime.datetime.utcnow(), "question": question,
                         "answer": answer, "sources": sources, "chunks": chunks})
    except Exception:
        pass  # logging must never break answering
