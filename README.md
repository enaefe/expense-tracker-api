# Expense Tracker API

A production-ready personal finance tracking API built with FastAPI. Features async database operations, JWT authentication, background task processing with Celery, and Redis caching — containerized with Docker for easy deployment.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy (async) |
| Migrations | Alembic |
| Auth | JWT (OAuth2 Bearer) + bcrypt |
| Cache | Redis |
| Task Queue | Celery |
| Containerization | Docker / Docker Compose |
| API Docs | Swagger UI / ReDoc |

---

## Features

- **User Authentication** — Register, login, and secure routes with JWT tokens
- **Expense CRUD** — Create, read, update, and delete expense entries
- **Category Management** — Organize expenses by category
- **Async Database Layer** — Non-blocking DB operations using async SQLAlchemy
- **Redis Caching** — Fast repeated query responses
- **Background Tasks** — Celery workers for async processing (e.g. summaries, reports)
- **Dockerized** — Full Docker Compose setup for local and production environments

---

## Project Structure

```
expense-tracker/
├── app/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   ├── tasks/           # Celery tasks
│   └── core/
│       ├── config.py
│       ├── security.py
│       └── database.py
├── alembic/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Redis
- Docker & Docker Compose *(optional but recommended)*

### Run with Docker

```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker-api.git
cd expense-tracker-api

docker-compose up --build
```

API docs available at: `http://localhost:8000/docs`

---

### Run Locally (without Docker)

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/Scripts/activate  # Windows (Git Bash)

# Install dependencies
pip install -r requirements.txt --break-system-packages
```

### Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/expense_tracker
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REDIS_URL=redis://localhost:6379/0
CELERY_BROKER_URL=redis://localhost:6379/0
```

### Run Migrations

```bash
PYTHONPATH=. alembic upgrade head
```

### Start the Server

```bash
uvicorn app.main:app --reload
```

---

## API Overview

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Create a new user account |
| POST | `/auth/login` | Authenticate and get JWT token |
| GET | `/expenses/` | List all expenses for current user |
| POST | `/expenses/` | Log a new expense |
| GET | `/expenses/{id}` | Get a specific expense |
| PUT | `/expenses/{id}` | Update an expense |
| DELETE | `/expenses/{id}` | Delete an expense |
| GET | `/categories/` | List expense categories |

---

## Roadmap

- [ ] Resolve bcrypt/passlib compatibility on latest Python versions
- [ ] Monthly summary reports via Celery scheduled tasks
- [ ] Expense analytics dashboard endpoint
- [ ] AWS deployment (EC2 + RDS)

---

## Author

**Enaefe Caleb Ajiri**
Backend Engineer | CS Student, Federal University Lokoja
[GitHub](https://github.com/enaefe) · [Email](mailto:enaajiri@gmail.com)