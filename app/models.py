from pydantic import BaseModel, Field
from typing import List

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3)

class QueryResponse(BaseModel):
    answer: str
    sources: List[str]
    chunks: List[str]
