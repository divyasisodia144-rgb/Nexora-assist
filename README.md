# NexoraAssist

Internal AI-powered knowledge assistant backend foundation built with **FastAPI**, **PostgreSQL**, and **Docker**.

## Project Overview
NexoraAssist helps employees quickly find answers from approved internal company documents via Slack (`/ask`). This repository contains the backend foundation phase (Week 1) of the 4-week MVP:
- Modular FastAPI backend structure
- PostgreSQL database connectivity with SQLAlchemy
- Environment-based configuration using `.env` (no hardcoded secrets)
- Docker & Docker Compose setup for local development
- Initial health-check endpoints and API documentation

## Tech Stack
- **Language:** Python 3.11+
- **Backend:** FastAPI, Uvicorn
- **Database:** PostgreSQL 16 (via SQLAlchemy & `psycopg[binary]`)
- **Configuration:** Pydantic Settings, python-dotenv
- **Containerization:** Docker & Docker Compose
- **Testing & Docs:** Swagger UI (`/docs`), Postman

## Folder Structure
```text
Nexora-assist/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI entry point
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── health.py        # Health & DB status endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py            # Environment settings
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py          # SQLAlchemy engine & session
│   └── schemas/
│       └── __init__.py          # Pydantic schemas (upcoming)
├── docs/
│   └── API_DOCS.md              # API endpoint documentation
├── .env.example                 # Environment variable template
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md