from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import create_db_and_tables
from app.routers import health, projects


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    create_db_and_tables()
    yield

app = FastAPI(
    title="Project Tasks API",
    version="0.1.0",
    description="A compact FastAPI REST API sample with validation, persistence, and tests.",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(projects.router)
