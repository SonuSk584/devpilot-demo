# devpilot-demo

## Usage

Start the server:

```bash
uvicorn main:app --reload
```

Available endpoints:

- **GET /** – Returns a welcome message.
- **POST /api/notes** – Create a new note (JSON body with `title` and optional `body`).
- **GET /api/notes** – Retrieve all stored notes.
- **GET /api/notes/count** – Get the total number of stored notes.


A tiny FastAPI app used to test DevPilot.
Run tests with `python -m pytest`.