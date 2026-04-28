# Configurable AI System

A simple FastAPI-based AI assistant project for analyzing customer messages and storing company analyses.

## What this repo includes

- `app.py` - FastAPI web application entry point
- `ai_engine.py` - AI analysis logic
- `database.py` - SQLAlchemy database models and persistence
- `templates/` - Jinja2 HTML templates
- `static/` - Static assets
- `test_engine.py` - Simple test example for the AI engine
- `requirements.txt` - Python dependencies

## Setup

1. Create a virtual environment:

```powershell
python -m venv venv
```

2. Activate the environment:

```powershell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. Create a `.env` file in the project root with your database URL, for example:

```text
DATABASE_URL=sqlite:///./app.db
```

## Run the application

```powershell
uvicorn app:app --reload --port 8000
```

Then open `http://127.0.0.1:8000` in your browser.

## Run tests

```powershell
pytest -q
```

## Notes

- Do not commit your virtual environment or `.env` file.
- This project currently uses local SQLite via `DATABASE_URL`.
- If you add new dependencies, update `requirements.txt`.
