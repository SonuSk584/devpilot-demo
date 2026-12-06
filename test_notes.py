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


def test_search_title_match():
    """Search should match notes by title fragment case‑insensitively."""
    client.post("/api/notes", json={"title": "My Special Note", "body": "Content"})
    response = client.get("/api/notes/search?q=special")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "My Special Note"
    assert data[0]["body"] == "Content"


def test_search_body_match():
    """Search should match notes by body fragment case‑insensitively."""
    client.post("/api/notes", json={"title": "Title", "body": "Important details here"})
    response = client.get("/api/notes/search?q=DETAILS")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Title"
    assert data[0]["body"] == "Important details here"


def test_search_no_match():
    """Search with a non‑matching query should return an empty list."""
    client.post("/api/notes", json={"title": "First", "body": "Alpha"})
    client.post("/api/notes", json={"title": "Second", "body": "Beta"})
    response = client.get("/api/notes/search?q=gamma")
    assert response.status_code == 200
    assert response.json() == []
