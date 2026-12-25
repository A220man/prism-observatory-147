from fastapi import FastAPI

app = FastAPI(title="prism-observatory-147", version="0.1.0")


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
        "endpoints": ["/health", "/api/status"],
    }
