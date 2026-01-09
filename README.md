# Book Reading Tracker

## Setup
pip install -r requirements.txt

## Run API
uvicorn backend.main:app --reload

## Run CLI
python cli/tracker.py list
python cli/tracker.py add --id 1 --title "clean code" --author "John"

## Run Tests
pytest --cov=backend --cov=cli

## Architecture
FastAPI chosen for speed & validation.
SQLite for lightweight persistence.
CLI communicates via REST.
Errors handled via HTTP codes & try/except.

## API Endpoints
GET /books
POST /books
GET /books/{id}
PUT /books/{id}
DELETE /books/{id}
GET /users/{user_id}/books
