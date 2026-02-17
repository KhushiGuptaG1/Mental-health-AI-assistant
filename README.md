# Mental Health AI Assistant

A web application providing mental health support through mood tracking, AI chat, and exercises.

## Structure
- `backend/`: FastAPI backend with authentication, mood tracking, chat, and exercises.
- `frontend/`: Static HTML/JS/CSS frontend.

## Setup
1. Follow `backend/README.md` for backend setup.
2. Follow `frontend/README.md` for frontend setup.
3. Configure `.env` in `backend/` with appropriate values.

## Running
- Backend: `cd backend && uvicorn app.main:app --reload`
- Frontend: `cd frontend/static && python -m http.server 8000`
- Docker: `cd backend && docker build -t mental-health-backend . && docker run -p 8000:8000 mental-health-backend`