# devpilot-demo

## Usage

Start the server with:

```bash
uvicorn main:app --reload
```

Available endpoints:

- **GET /** – Landing endpoint returning a welcome message.
- **POST /api/notes** – Create a new note.
- **GET /api/notes** – Retrieve all stored notes.
- **GET /api/notes/count** – Get the count of stored notes.


A tiny FastAPI app used to test DevPilot.
Run tests with `python -m pytest`.