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


def test_pagination():
    # Create three notes
    client.post("/api/notes", json={"title": "Note1", "body": "Body1"})
    client.post("/api/notes", json={"title": "Note2", "body": "Body2"})
    client.post("/api/notes", json={"title": "Note3", "body": "Body3"})
    # Request with limit=2 and offset=1 should return Note2 and Note3
    resp = client.get("/api/notes?limit=2&offset=1")
    assert resp.status_code == 200
    assert resp.json() == [
        {"title": "Note2", "body": "Body2"},
        {"title": "Note3", "body": "Body3"},
    ]


def test_total_count_header():
    # Create three notes
    client.post("/api/notes", json={"title": "Note1", "body": "Body1"})
    client.post("/api/notes", json={"title": "Note2", "body": "Body2"})
    client.post("/api/notes", json={"title": "Note3", "body": "Body3"})
    resp = client.get("/api/notes?limit=2&offset=1")
    assert resp.status_code == 200
    assert resp.headers.get("X-Total-Count") == "3"


def test_invalid_limit():
    resp = client.get("/api/notes?limit=0")
    assert resp.status_code == 422


def test_delete_all_notes():
    # Create two notes
    client.post("/api/notes", json={"title": "Note1", "body": "Body1"})
    client.post("/api/notes", json={"title": "Note2", "body": "Body2"})
    # Delete all notes
    resp = client.delete("/api/notes")
    assert resp.status_code == 200
    assert resp.json() == {"deleted": 2}
    # Ensure list is now empty
    assert client.get("/api/notes").json() == []
