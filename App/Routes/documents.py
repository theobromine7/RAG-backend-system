from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from App.Db.database import get_db
from App.Db.models import Document
from App.tasks import process_document

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/")
def upload_document(filename: str, content: str, db: Session = Depends(get_db)):

    doc = Document(
        filename=filename,
        content=content
    )

    db.add(doc)
    db.commit()
    db.refresh(doc)

    process_document.delay(doc.id)

    return {
        "document_id": doc.id,
        "message": "Document uploaded and processing started"
    }