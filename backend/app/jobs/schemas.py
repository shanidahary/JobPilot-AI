import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# The only values allowed for seniority. Pydantic rejects anything else with a 422 error.
Seniority = Literal["intern", "junior", "mid", "senior", "lead"]


class JobBase(BaseModel):
    """Fields shared by JobCreate and JobRead."""

    # Required (no default), 1..200 characters, like String(200) in the model.
    title: str = Field(min_length=1, max_length=200)

    company: str = Field(min_length=1, max_length=200)

    description: str = Field(min_length=1)

    # Optional: may be missing or null. "= None" in Field(default=None) makes it optional.
    location: str | None = Field(default=None, max_length=200)

    employment_type: str | None = Field(default=None, max_length=50)

    seniority: Seniority | None = None

    source_url: str | None = Field(default=None, max_length=500)
    posted_at: datetime | None = None


class JobCreate(JobBase):
    """Body of POST /jobs. The server fills id, is_active, created_at and updated_at."""


class JobUpdate(BaseModel):
    """Body of PATCH /jobs/{id}. Every field is optional: send only what changes."""

    title: str | None = Field(default=None, min_length=1, max_length=200)

    company: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, min_length=1)
    location: str | None = Field(default=None, max_length=200)
    employment_type: str | None = Field(default=None, max_length=50)
    seniority: Seniority | None = None
    source_url: str | None = Field(default=None, max_length=500)
    posted_at: datetime | None = None
    is_active: bool | None = None


class JobRead(JobBase):
    """What the API returns. Built from a Job ORM object."""

    # Lets Pydantic read attributes of an object (job.title), not only dict keys.
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime
