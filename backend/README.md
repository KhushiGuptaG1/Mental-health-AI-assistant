# Mental Health AI Assistant - Backend

## Setup
1. Copy `.env.example` to `.env` and configure variables.
2. Install dependencies: `pip install -r requirements.txt`.
3. Initialize database: `alembic init migrations`, then configure `alembic.ini` and `migrations/env.py`.
4. Run migrations: `alembic revision --autogenerate -m "Initial migration"` and `alembic upgrade head`.
5. Start server: `uvicorn app.main:app --reload`.

## Endpoints
- **Auth**: `/auth/register`, `/auth/token`
- **Users**: `/users/me`
- **Mood**: `/mood/` (POST, GET)
- **Chat**: `/chat/` (POST, GET)
- **Exercises**: `/exercises/` (GET)

## Docker
Build and run: `docker build -t mental-health-backend . && docker run -p 8000:8000 mental-health-backend`