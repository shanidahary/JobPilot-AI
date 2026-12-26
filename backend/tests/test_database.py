"""Integration test: needs PostgreSQL running (docker compose up -d)."""

from app.core.database import check_db_connection


def test_check_db_connection_ok():
    result = check_db_connection()
    assert result == 1
