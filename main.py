"""prism-observatory-147 - Main entry point."""

from prism_observatory.health import app as app

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
