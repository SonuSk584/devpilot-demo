# devpilot-demo

A tiny FastAPI app used to test DevPilot.
Run tests with `python -m pytest`.

## Usage

Start the server with:

    uvicorn main:app --reload

Available endpoints:

- GET /
- POST /api/notes
- GET /api/notes
- GET /api/notes/count