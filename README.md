# BEON.tech AI Agent API

FastAPI scaffolding for a BEON.tech technical interview project. Provides a modular base for building an AI agent API with LangChain integration.

## Tech Stack

- **Python 3.12+** (managed via [`uv`](https://docs.astral.sh/uv/))
- **FastAPI** (with the standard CLI/server extras)
- **Pydantic & pydantic-settings** for models and configuration
- **LangChain** for LLM integration
- **pytest** for testing

## Project Structure

```
beon_tech_interview/
├── main.py                  # FastAPI app entrypoint (lifespan + /health)
├── pyproject.toml           # Project metadata and dependencies
├── uv.lock                  # Locked dependency versions
├── .python-version          # Pins Python 3.12
├── .env.example             # Example environment variables (copy to .env)
├── api/
│   ├── dependencies.py      # Shared FastAPI dependencies (get_settings)
│   ├── config/
│   │   └── settings.py      # Pydantic BaseSettings (reads .env)
│   ├── models/
│   │   └── test.py          # Example Pydantic request/response model
│   ├── routes/
│   │   └── test.py          # Example APIRouter (POST /test_prefix/test)
│   ├── services/
│   │   └── llm.py           # LLM service stub (LangChain integration placeholder)
│   └── templates/           # Prompt templates (empty)
└── tests/
    ├── conftest.py          # pytest fixtures (TestClient)
    └── test_main.py         # Health endpoint test
```

## Setup & Run

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12+.

```bash
uv sync                     # Install dependencies
copy .env.example .env      # Configure environment variables
uv run fastapi dev          # Start the dev server with hot reload (http://localhost:8000)
```

API docs available at `/docs` (Swagger UI).

## Endpoints

| Method | Path                  | Description            |
|--------|-----------------------|------------------------|
| GET    | `/health`             | Health check           |
| POST   | `/test_prefix/test`   | Example route          |

## Testing

```bash
uv run pytest
```

## Extending the Scaffold

- **New endpoints:** add an `APIRouter` in `api/routes/` and register it in `main.py` via `app.include_router(...)`.
- **New models:** define Pydantic `BaseModel` classes in `api/models/`.
- **Configuration:** add fields to `Settings` in `api/config/settings.py` (loaded from `.env`).
- **LLM integration:** implement the service in `api/services/llm.py`.
- **Prompt templates:** place files in `api/templates/`.
