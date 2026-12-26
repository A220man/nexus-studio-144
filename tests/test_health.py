"""Health check tests for nexus-studio-144 FastAPI app."""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    """GET /health returns 200 with expected fields."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "nexus-studio-mcp"
    assert "version" in data


def test_status_endpoint():
    """GET /status returns MCP status."""
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "nexus-studio-mcp"
    assert data["version"] == "0.1.0"
