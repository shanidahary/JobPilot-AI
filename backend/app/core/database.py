from sqlalchemy import create_engine, text

from app.core.config import settings

engine = create_engine(settings.database_url)


def check_db_connection() -> int:
    """Run SELECT 1 to prove the database answers. Returns 1 on success."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar()
