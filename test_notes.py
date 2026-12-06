import pytest
from fastapi.testclient import TestClient

from main import NOTES, app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_notes():
    NOTES.clear()


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello from devpilot-demo"}


def test_create_note():
    response = client.post("/api/notes", json={"title": "Hi", "body": "There"})
    assert response.status_code == 200
    assert response.json() == {"title": "Hi", "body": "There"}


def test_list_notes_empty():
    assert client.get("/api/notes").json() == []


def test_notes_count_zero():
    """When no notes are stored, count should be zero."""
    response = client.get("/api/notes/count")
    assert response.status_code == 200
    assert response.json() == {"count": 0}


def test_notes_count_after_two_creations():
    """After creating two notes, count should be two."""
    client.post("/api/notes", json={"title": "Note1", "body": "Body1"})
    client.post("/api/notes", json={"title": "Note2", "body": "Body2"})
    response = client.get("/api/notes/count")
    assert response.status_code == 200
    assert response.json() == {"count": 2}


def test_delete_all_notes():
    """Create two notes, delete all, and verify count and empty list."""
    client.post("/api/notes", json={"title": "Note1", "body": "Body1"})
    client.post("/api/notes", json={"title": "Note2", "body": "Body2"})
    del_response = client.delete("/api/notes")
    assert del_response.status_code == 200
    assert del_response.json() == {"deleted": 2}
    # After deletion, list should be empty
    list_response = client.get("/api/notes")
    assert list_response.status_code == 200
    assert list_response.json() == []
