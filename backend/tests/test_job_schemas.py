"""Unit tests for the job schemas: only Pydantic, no database needed."""

import pytest
from pydantic import ValidationError

from app.jobs.schemas import JobCreate, JobUpdate


def test_job_create_valid():
    job = JobCreate(
        title="Backend Developer", company="Acme", description="Python, SQL"
    )

    assert job.title == "Backend Developer"
    assert job.location is None  # optional field that was not sent


def test_job_create_empty_title_rejected():
    with pytest.raises(ValidationError):
        JobCreate(title="", company="Wix", description="C#, .NET, Docker")


def test_job_create_invalid_seniority_rejected():
    with pytest.raises(ValidationError):
        JobCreate(
            title="Software Developer",
            company="Wix",
            description="C#, .NET, Docker",
            seniority="banana",
        )


def test_job_update_keeps_only_sent_fields():
    update = JobUpdate(location="Tel Aviv")

    assert update.model_dump(exclude_unset=True) == {"location": "Tel Aviv"}
