"""Jobs API endpoints (HTTP layer).

Kept thin: validation is done by the Pydantic schemas, storage by SQLAlchemy.
Business logic moves to service.py when it appears (duplicate detection, Task 7).
"""

import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.jobs.models import Job
from app.jobs.schemas import JobCreate, JobRead, JobUpdate

# All endpoints here start with /jobs and are grouped under "jobs" in /docs.
router = APIRouter(prefix="/jobs", tags=["jobs"])

# "A Session that FastAPI gets from get_db()". Written once, used in every endpoint.
DbSession = Annotated[Session, Depends(get_db)]


def get_job_or_404(db: Session, job_id: uuid.UUID) -> Job:
    """Load a job by id, or stop the request with 404. Shared by all /{job_id} endpoints."""
    job = db.get(Job, job_id)

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Job not found"
        )
    return job


@router.post("", response_model=JobRead, status_code=status.HTTP_201_CREATED)
def create_job(data: JobCreate, db: DbSession):
    """Create a job from the request body and return it with its new id."""
    job = Job(**data.model_dump())

    db.add(job)
    db.commit()
    db.refresh(job)  # loads what Postgres filled in, like created_at

    return job


@router.get("", response_model=list[JobRead])
def list_jobs(db: DbSession):
    """Return all jobs, newest first."""
    query = select(Job).order_by(Job.created_at.desc())

    return db.scalars(query).all()


@router.get("/{job_id}", response_model=JobRead)
def get_job(job_id: uuid.UUID, db: DbSession):
    """Return one job, or 404 if it does not exist."""
    job = get_job_or_404(db, job_id)

    return job


@router.patch("/{job_id}", response_model=JobRead)
def update_job(job_id: uuid.UUID, data: JobUpdate, db: DbSession):
    """Change only the fields that were sent, and return the updated job."""
    job = get_job_or_404(db, job_id)

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(job, key, value)

    db.commit()
    db.refresh(job)

    return job


@router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id: uuid.UUID, db: DbSession):
    """Delete a job. 204 means success with no response body."""
    job = get_job_or_404(db, job_id)

    db.delete(job)
    db.commit()
