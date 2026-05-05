from fastapi import FastAPI
from app.api.v1.document_endpoint import router as document_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
)

app.include_router(
    document_router, prefix="/api/v1"
)


@app.get("/")
async def home() -> dict[str, str]:
    return {
        "message": settings.APP_NAME + f" with Version : {settings.APP_VERSION} is running",
        "environment": settings.APP_ENV,
    }


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "environment": settings.APP_ENV,
    }
