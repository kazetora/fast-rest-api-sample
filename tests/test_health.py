def test_health_returns_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_openapi_docs_are_available(client):
    response = client.get("/docs")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_health_openapi_schema_matches_response(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    schema = response.json()
    health_response = schema["paths"]["/health"]["get"]["responses"]["200"]
    json_content = health_response["content"]["application/json"]
    health_schema = schema["components"]["schemas"]["HealthResponse"]

    assert json_content["schema"] == {"$ref": "#/components/schemas/HealthResponse"}
    assert json_content["example"] == {"status": "ok"}
    assert health_schema["properties"] == {
        "status": {"type": "string", "const": "ok", "title": "Status"}
    }
