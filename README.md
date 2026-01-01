# FastAPI Template

A simple FastAPI template project managed with `uv`.

## Project Structure

- `app/`: Application source code
    - `main.py`: Entry point
    - `routers/`: API route definitions
    - `models/`: Database models
    - `schemas/`: Pydantic schemas
    - `crud/`: Database operations
    - `core/`: Core functionality (security, config)
- `alembic/`: Database migrations

## Prerequisites

- Python 3.13+
- `uv` (Fast Python package installer and resolver)

## Local Development

### 1. Install dependencies

```bash
uv sync
```

### 2. Run the application

```bash
uv run uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.
Documentation is available at `http://localhost:8000/docs`.

### 3. Database Migrations

This project uses Alembic for database migrations.

#### Create a new migration

To automatically generate a migration file based on your model changes:

```bash
uv run alembic revision --autogenerate -m "Description of changes"
```

#### Apply migrations

To apply all pending migrations (update database to the latest version):

```bash
uv run alembic upgrade head
```

## Docker

### 1. Build the image

```bash
docker build -t fast-api-template .
```

### 2. Run the container

```bash
docker run -p 8000:8000 fast-api-template
```

Access the application at `http://localhost:8000`.
