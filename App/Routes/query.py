from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import numpy as np

from App.Services.llm import generate_answer
from App.Db.database import get_db
from App.Db.models import Chunk
from App.Services.embedding import get_embedding

router = APIRouter(prefix="/query", tags=["Query"])


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


@router.get("/")
def query(q: str, db: Session = Depends(get_db)):

    query_embedding = get_embedding(q)

    chunks = db.query(Chunk).all()

    scored = []

    for c in chunks:
        score = cosine_similarity(query_embedding, c.embedding)
        scored.append((score, c.content))

    scored.sort(reverse=True)

    top_results = [c[1] for c in scored[:3]]

    return {
        "query": q,
        "results": top_results
    }