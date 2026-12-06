from fastapi import FastAPI, Query, Response
import json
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
def list_notes(
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    """Return stored notes with pagination.

    Returns a JSON list of notes limited by `limit` and starting at `offset`.
    Includes an `X-Total-Count` header with the total number of notes.
    """
    total = len(NOTES)
    paged = NOTES[offset : offset + limit]
    return Response(
        content=json.dumps([n.model_dump() for n in paged]),
        media_type="application/json",
        headers={"X-Total-Count": str(total)}
    )

@app.get("/api/notes/count")
def count_notes():
    """Return the number of stored notes."""
    return {"count": len(NOTES)}


@app.delete("/api/notes")
def delete_all_notes():
    """Delete all notes and return the number removed."""
    deleted = len(NOTES)
    NOTES.clear()
    return {"deleted": deleted}