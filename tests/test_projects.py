def test_project_create_list_get_update_delete_flow(client):
    create_response = client.post(
        "/projects",
        json={"name": "API Sample", "description": "Portfolio backend sample"},
    )

    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["name"] == "API Sample"
    assert created["description"] == "Portfolio backend sample"
    assert "created_at" in created
    assert created["created_at"].endswith(("Z", "+00:00"))

    list_response = client.get("/projects")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    get_response = client.get("/projects/1")
    assert get_response.status_code == 200
    assert get_response.json() == created

    update_response = client.patch(
        "/projects/1",
        json={"name": "Updated API Sample"},
    )
    assert update_response.status_code == 200
    updated = update_response.json()
    assert updated["id"] == 1
    assert updated["name"] == "Updated API Sample"
    assert updated["description"] == "Portfolio backend sample"

    delete_response = client.delete("/projects/1")
    assert delete_response.status_code == 204
    assert delete_response.content == b""

    missing_response = client.get("/projects/1")
    assert missing_response.status_code == 404
    assert missing_response.json() == {"detail": "Project not found"}


def test_missing_project_returns_404(client):
    response = client.get("/projects/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Project not found"}


def test_project_name_is_required(client):
    response = client.post("/projects", json={"description": "Missing name"})

    assert response.status_code == 422
