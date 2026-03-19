from fastapi import FastAPI
from App.Routes import jobs, query,documents
from App.Db.database import engine
from App.Db import models

models.Base.metadata.create_all(bind=engine)
App = FastAPI(title="RAG Job Processing System")


App.include_router(query.router)
App.include_router(documents.router)

@App.get("/")
def root():
    return {"message": "Backend is running"}