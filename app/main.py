from fastapi import FastAPI

from app.api.routes import health
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="Internal AI-powered knowledge assistant backend foundation",
    version="0.1.0",
)

app.include_router(health.router)


@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "docs": "/docs",
    }