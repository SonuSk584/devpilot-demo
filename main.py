from fastapi import FastAPI, HTTPException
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


@app.delete("/api/notes/{index}")
def delete_note(index: int):
    """Remove the note at the given index and return it.
    Returns 404 if the index is out of range.
    """
    try:
        note = NOTES.pop(index)
        return note.model_dump()
    except IndexError:
        raise HTTPException(status_code=404, detail="Note not found")