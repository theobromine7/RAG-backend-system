from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from App.Db.database import get_db
from App.Db.models import Job
# from App.tasks import process_job   # ← import the task

# router = APIRouter(prefix="/jobs", tags=["Jobs"])


# @router.post("/")
# def create_job(task_type: str, db: Session = Depends(get_db)):

#     job = Job(
#         task_type=task_type,
#         status="pending"
#     )

#     db.add(job)
#     db.commit()
#     db.refresh(job)

#     # send job to celery
#     process_job.delay(job.id, task_type)

#     return {
#         "job_id": job.id,
#         "status": job.status
#     }