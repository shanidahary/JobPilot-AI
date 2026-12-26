"""SQLAlchemy model of the jobs table. Schema changes go through Alembic migrations."""

import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Job(Base):
    """A job posting saved by the user."""

    __tablename__ = "jobs"

    # Primary key: a new random UUID is created in Python for every new job.
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    title: Mapped[str] = mapped_column(String(200))
    company: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)

    location: Mapped[str | None] = mapped_column(String(200))
    employment_type: Mapped[str | None] = mapped_column(String(50))
    # Plain string, no DB enum: the allowed values are validated in schemas.py.
    seniority: Mapped[str | None] = mapped_column(String(50))
    source_url: Mapped[str | None] = mapped_column(String(500))
    posted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Python-side default only (no DEFAULT in the DB): every insert goes through the app.
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Filled automatically by PostgreSQL (server_default) when a row is created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    # Same, and also updated automatically by SQLAlchemy on every UPDATE.
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
