from fastapi import FastAPI

from app.api.health import router as health_router
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Agentic AI application for automated GitHub pull request reviews.",
)

app.include_router(health_router)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to AI Code Review Agent",
        "documentation": "/docs",
        "health": "/health",
    }
