def create_project(client) -> int:
    response = client.post(
        "/projects",
        json={"name": "Task API Project", "description": "Container for task tests"},
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_task_create_list_get_update_delete_flow(client):
    project_id = create_project(client)

    create_response = client.post(
        f"/projects/{project_id}/tasks",
        json={
            "title": "Draft API schema",
            "description": "Define request and response models",
            "status": "todo",
        },
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["project_id"] == project_id
    assert created["title"] == "Draft API schema"
    assert created["description"] == "Define request and response models"
    assert created["status"] == "todo"
    assert "created_at" in created

    list_response = client.get(f"/projects/{project_id}/tasks")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    get_response = client.get("/tasks/1")
    assert get_response.status_code == 200
    assert get_response.json() == created

    update_response = client.patch(
        "/tasks/1",
        json={"status": "in_progress", "title": "Implement API schema"},
    )
    assert update_response.status_code == 200
    updated = update_response.json()
    assert updated["id"] == 1
    assert updated["status"] == "in_progress"
    assert updated["title"] == "Implement API schema"

    delete_response = client.delete("/tasks/1")
    assert delete_response.status_code == 204
    assert delete_response.content == b""

    missing_response = client.get("/tasks/1")
    assert missing_response.status_code == 404
    assert missing_response.json() == {"detail": "Task not found"}


def test_project_tasks_list_newest_first(client):
    project_id = create_project(client)

    first_response = client.post(
        f"/projects/{project_id}/tasks",
        json={"title": "First task", "status": "todo"},
    )
    assert first_response.status_code == 201
    first = first_response.json()

    second_response = client.post(
        f"/projects/{project_id}/tasks",
        json={"title": "Second task", "status": "todo"},
    )
    assert second_response.status_code == 201
    second = second_response.json()

    list_response = client.get(f"/projects/{project_id}/tasks")

    assert list_response.status_code == 200
    assert list_response.json() == [second, first]


def test_tasks_require_existing_project(client):
    list_response = client.get("/projects/999/tasks")
    assert list_response.status_code == 404
    assert list_response.json() == {"detail": "Project not found"}

    create_response = client.post(
        "/projects/999/tasks",
        json={"title": "Impossible task", "status": "todo"},
    )
    assert create_response.status_code == 404
    assert create_response.json() == {"detail": "Project not found"}


def test_missing_task_returns_404(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_task_rejects_invalid_status(client):
    project_id = create_project(client)

    create_response = client.post(
        f"/projects/{project_id}/tasks",
        json={"title": "Invalid status task", "status": "blocked"},
    )
    assert create_response.status_code == 422

    valid_response = client.post(
        f"/projects/{project_id}/tasks",
        json={"title": "Valid task", "status": "todo"},
    )
    assert valid_response.status_code == 201
    task_id = valid_response.json()["id"]

    update_response = client.patch(f"/tasks/{task_id}", json={"status": "blocked"})
    assert update_response.status_code == 422
