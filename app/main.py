from fastapi import FastAPI

from app.routers import health

app = FastAPI(
    title="Project Tasks API",
    version="0.1.0",
    description="A compact FastAPI REST API sample with validation, persistence, and tests.",
)

app.include_router(health.router)
