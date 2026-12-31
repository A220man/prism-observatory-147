"""prism-observatory-147 - Main entry point."""

from prism_observatory.health import app as health_app
from prism_observatory.models import router as models_router

from fastapi import FastAPI

app = FastAPI(title="prism-observatory-147", version="0.1.0")
app.include_router(models_router)


@app.get("/health", include_in_schema=True)
async def health_check():
    """Return health status."""
    return {"status": "healthy", "service": "prism-observatory-147"}


@app.get("/api/status", include_in_schema=True)
async def api_status():
    """Return API status and basic info."""
    return {
        "status": "ok",
        "service": "prism-observatory-147",
        "version": "0.1.0",
        "endpoints": ["/health", "/api/status", "/api/models"],
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
