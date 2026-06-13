# FastAPI REST API Sample

This is a compact REST API sample built with FastAPI, SQLModel, and SQLite. It is designed as a backend portfolio sample that shows how to structure a small, practical API with validation, persistence, documentation, and tests.

The API models a simple project and task workflow, making it easy to review the core backend patterns without extra product complexity.

## What It Demonstrates

- Clean FastAPI project structure
- RESTful endpoints for projects and tasks
- Pydantic/SQLModel validation
- SQLite persistence through SQLModel
- Swagger/OpenAPI documentation
- Simple, predictable error responses
- Pytest endpoint tests with isolated test database

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- SQLite
- Uvicorn
- pytest

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Run Locally

```bash
uvicorn app.main:app --reload
```

The app stores local sample data in `portfolio.db`. Delete that file to reset the local SQLite database.

Once the server is running, open:

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Run Tests

```bash
python -m pytest -v
```

## Endpoints

- `GET /health`
- `GET/POST /projects`
- `GET/PATCH/DELETE /projects/{project_id}`
- `GET/POST /projects/{project_id}/tasks`
- `GET/PATCH/DELETE /tasks/{task_id}`

## Example Requests

Create a project:

```bash
curl -X POST http://127.0.0.1:8000/projects \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Portfolio API",
    "description": "Backend sample project"
  }'
```

Create a task for that project, replacing `1` with the project ID returned above:

```bash
curl -X POST http://127.0.0.1:8000/projects/1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Document API endpoints",
    "description": "Add concise usage examples",
    "status": "todo"
  }'
```

Update a task, replacing `1` with the task ID returned above:

```bash
curl -X PATCH http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress"
  }'
```

Example task response:

```json
{
  "title": "Document API endpoints",
  "description": "Add concise usage examples",
  "status": "in_progress",
  "id": 1,
  "project_id": 1,
  "created_at": "2026-06-13T02:30:00Z"
}
```

## Why This Sample Exists

Small backend projects are common in client work: CRUD APIs, internal tools, admin workflows, and lightweight service integrations. This sample is meant to be easy to skim in a portfolio or Upwork proposal while still showing the fundamentals clients care about: clear structure, validation, persistence, API documentation, error handling, and automated tests.
