from App.celery_worker import celery_app
from App.Db.database import SessionLocal
from App.Db.models import Document, Chunk
from App.Services.chunker import chunk_text


from App.Services.embedding import get_embedding

@celery_app.task
def process_document(document_id):

    db = SessionLocal()

    doc = db.query(Document).filter(Document.id == document_id).first()

    chunks = chunk_text(doc.content)

    for c in chunks:

        emb = get_embedding(c)

        chunk = Chunk(
            document_id=doc.id,
            content=c,
            embedding=emb
        )

        db.add(chunk)

    db.commit()

    print(f"Created {len(chunks)} chunks with embeddings")