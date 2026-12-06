from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Note(BaseModel):
    """A short note."""
    title: str = Field(..., min_length=1, description="Note title")
    body: str = Field("", description="Note body")


NOTES: list[Note] = []


@app.get("/")
def home():
    """Landing endpoint."""
    return {"message": "Hello from devpilot-demo"}


@app.post("/api/notes")
def create_note(note: Note):
    """Store a note and return it."""
    NOTES.append(note)
    return note.model_dump()


@app.get("/api/notes")
def list_notes():
    """Return all stored notes."""
    return [n.model_dump() for n in NOTES]

@app.get("/api/notes/count")
def count_notes():
    """Return the number of stored notes."""
    return {"count": len(NOTES)}


@app.delete("/api/notes")
def delete_all_notes():
    """Remove all notes and return the number deleted."""
    count = len(NOTES)
    NOTES.clear()
    return {"deleted": count}