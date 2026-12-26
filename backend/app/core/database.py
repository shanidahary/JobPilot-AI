"""Database access: one engine for the app, a Session per request, and the ORM Base."""

from collections.abc import Iterator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url)

# A factory: every call SessionLocal() creates a new Session bound to our engine.
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Parent class of all ORM models. Keeps the list of all tables."""


def check_db_connection() -> int:
    """Run SELECT 1 to prove the database answers. Returns 1 on success."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar()


def get_db() -> Iterator[Session]:
    """FastAPI dependency: one Session per request, always closed at the end."""
    with SessionLocal() as session:
        yield session  # the endpoint runs here; the session closes after it returns
