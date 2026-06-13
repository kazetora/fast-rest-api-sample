from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError

from app.main import create_app
from app.models import Task


def test_test_app_does_not_create_production_database():
    production_db = Path("portfolio.db")
    production_db.unlink(missing_ok=True)

    try:
        app = create_app(create_tables_on_startup=False)

        with TestClient(app) as client:
            response = client.get("/health")

        assert response.status_code == 200
        assert not production_db.exists()
    finally:
        production_db.unlink(missing_ok=True)


def test_database_rejects_orphan_tasks(session):
    session.add(Task(project_id=999, title="Orphan task"))

    with pytest.raises(IntegrityError):
        session.commit()

    session.rollback()
