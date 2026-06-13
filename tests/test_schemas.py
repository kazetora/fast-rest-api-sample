from datetime import datetime

from app.schemas import TaskRead


def test_task_read_created_at_serializes_with_utc_marker():
    task = TaskRead(
        id=1,
        project_id=1,
        title="Document API",
        description=None,
        status="todo",
        created_at=datetime(2026, 6, 13, 2, 0),
    )

    assert task.model_dump(mode="json")["created_at"].endswith(("Z", "+00:00"))
