from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.models import QueryRequest, QueryResponse
from app.utils.pdf_processor import extract_text, chunk_text
from app.utils.embeddings import get_embedding
from app.database.chroma_client import add_chunks
from app.database.mongo_client import log_query
from app.rag.chain import ask_question

bp = Blueprint("api", __name__)

@bp.route('/health')
def health():
    return {'status': 'ok'}

@bp.route('/papers', methods=['POST'])
def upload_papers():
    files = request.files.getlist('files')
    if not files:
        return jsonify({'error': 'no files uploaded'}), 400
    documents = []
    for f in files:
        chunks = chunk_text(extract_text(f.read()))
        add_chunks(chunks, [get_embedding(c) for c in chunks], f.filename)
        documents.append({'document': f.filename, 'chunks': len(chunks)})
    return jsonify({'status': 'success', 'documents': documents}), 201

@bp.route('/query', methods=['POST'])
def query():
    try:
        req = QueryRequest(**request.get_json(force=True))
    except ValidationError as e:
        return jsonify({'error': e.errors()}), 422
    answer, sources, chunks = ask_question(req.question)
    log_query(req.question, answer, sources, chunks)
    return jsonify(QueryResponse(answer=answer, sources=sources, chunks=chunks).model_dump())
