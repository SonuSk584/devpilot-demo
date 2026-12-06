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


def test_delete_note_success():
    # Create a note first
    created = client.post("/api/notes", json={"title": "DeleteMe", "body": "Bye"}).json()
    # Delete the note
    response = client.delete("/api/notes/0")
    assert response.status_code == 200
    assert response.json() == created
    # Ensure notes list is now empty
    assert client.get("/api/notes").json() == []


def test_delete_note_not_found():
    # Ensure no notes exist (fixture clears)
    response = client.delete("/api/notes/0")
    assert response.status_code == 404
    assert response.json() == {"detail": "Note not found"}
