"""Basic endpoint tests for the Flask service."""

from app import app


def test_health_returns_healthy_status():
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_root_returns_welcome_message():
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.get_json() == {"message": "Welcome to the Flask service!"}
