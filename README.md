# JobPilot AI

A full stack career platform that connects a candidate's verified profile with analyzed job postings and
explains the gap between them: explainable job matching, skill gap analysis and an application tracker,
with AI used where it helps and kept under strict control.

> **Status: work in progress.** The backend foundations are in place (see [Roadmap](#roadmap)).
> Features marked *planned* below are designed but not built yet.

## Tech stack

| Area | Technology |
|---|---|
| API | Python 3.12, FastAPI, Pydantic v2 |
| Database | PostgreSQL 17 (Docker Compose), SQLAlchemy 2.0, Alembic |
| Tooling | uv, pytest, Ruff |
| Frontend (*planned*) | Next.js, TypeScript |
| AI (*planned*) | LLM provider behind an interface, structured output validated with Pydantic |

## Design decisions

These are the decisions that shape the codebase, and the reasons behind them.

**1. Modular monolith, not microservices.**
One FastAPI app, split into modules by domain (`jobs`, later `profiles`, `matching`, `applications`, `auth`).
There is one developer and one domain, with no need for independent scaling or deployment. Clear module
boundaries keep the option to split a module out later, without paying the cost of a distributed system now.

**2. Layers are added when they are needed.**
A module starts with a model, schemas and a router. A service layer is extracted when real business logic
appears (the first case is duplicate job detection), and a repository layer when queries repeat or need to be
isolated in tests. Every layer in the code has a concrete reason to exist.

**3. The match score is computed by deterministic code, never by an LLM.** *(planned)*
Matching is a set of pure functions: requirements + profile skills in, score + breakdown out. The same input
always gives the same result, it can be unit tested without a database or a model, and every point in the score
can be explained. An LLM may *describe* the result in words, but it never produces the number. The score is an
explainable match score, not a "probability of getting hired". Each result stores an `algorithm_version`, so old
results stay reproducible after the algorithm changes.

**4. The AI layer never writes to the database.** *(planned)*
LLM output is treated as untrusted input. It is validated against a Pydantic schema, and the raw output is
stored separately (`job_analyses`, JSONB) from approved data (`job_requirements`). Services decide what gets
saved, and anything that ends up in the user's profile is reviewed and approved by the user first. This keeps an
audit trail, makes it possible to re-run an analysis with a new prompt, and keeps invented data out of the profile.

**5. The LLM sits behind an interface, with a mock for tests.** *(planned)*
All model calls go through an `LLMClient` interface. Tests use a `MockLLMClient`, so they are fast, free and
deterministic, and the provider can be swapped without touching business logic. Prompts are versioned and the
`prompt_version` is stored with every result.

**6. Humans approve every external action.** *(planned)*
The AI agent gets read-only tools by default. Nothing is submitted, sent or changed outside the app without
explicit user approval. Agent tools receive the user's id from the request context, never as an argument chosen
by the model, so the agent can only reach the current user's data.

**7. Simple, conventional database design.**
UUID primary keys and `created_at` / `updated_at` on every table. Schema changes go only through Alembic
migrations. SQLAlchemy runs in sync mode until there is a measured need for async.

## Getting started

**Requirements:** Docker, [uv](https://docs.astral.sh/uv/) and Git.

```bash
# 1. Start PostgreSQL (from the repository root)
docker compose up -d

# 2. Configure the backend
cd backend
cp .env.example .env
#    then set DATABASE_URL in .env to match docker-compose.yml:
#    DATABASE_URL=postgresql+psycopg://jobpilot:jobpilot_dev@localhost:5432/jobpilot

# 3. Install dependencies and create the database tables
uv sync
uv run alembic upgrade head

# 4. Run the API
uv run uvicorn app.main:app --reload
```

Then open http://localhost:8000/health and the interactive API docs at http://localhost:8000/docs.

**Tests and lint** (from `backend/`; the database tests need PostgreSQL running):

```bash
uv run pytest
uv run ruff check .
```

## Project structure

```
backend/
├── app/
│   ├── main.py          # FastAPI app
│   ├── core/            # settings and database engine
│   └── jobs/            # jobs module (SQLAlchemy model, Pydantic schemas)
├── alembic/             # database migrations
└── tests/
docker-compose.yml       # PostgreSQL for local development
```

## Roadmap

- [x] Project setup, `GET /health`, first tests
- [x] Settings, PostgreSQL in Docker Compose, SQLAlchemy connection
- [x] `Job` model and first Alembic migration
- [ ] Job CRUD API with filtering, pagination and duplicate detection
- [ ] Basic web UI (Next.js)
- [ ] AI job analysis with structured output and an evaluation set
- [ ] Tool-calling AI agent with read-only tools
- [ ] Auth, resume upload, profile review, explainable matching, skill gaps, application tracker
