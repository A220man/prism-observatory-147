"""Tests for the health check endpoint using FastAPI TestClient."""

from fastapi.testclient import TestClient

from prism_observatory.health import app


def test_health_endpoint():
    """GET /health returns 200 with JSON status."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "prism-observatory-147"


def test_api_status_endpoint():
    """GET /api/status returns 200 with system info."""
    client = TestClient(app)
    response = client.get("/api/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "prism-observatory-147"
    assert data["version"] == "0.1.0"
    assert "/health" in data["endpoints"] or "/api/status" in data["endpoints"]
