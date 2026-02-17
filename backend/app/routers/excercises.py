from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.routers.auth import get_current_user
from app.db.models import User


router = APIRouter(prefix="/exercises", tags=["exercises"])


class Exercise(BaseModel):
    name: str
    description: str


# Sample mental health exercises
EXERCISES = [
    Exercise(name="Deep Breathing", description="Inhale for 4 seconds, hold for 4, exhale for 4. Repeat 5 times."),
    Exercise(name="Gratitude Journal", description="Write down 3 things you're grateful for today."),
]


@router.get("/", response_model=list[Exercise])
async def get_exercises(current_user: User = Depends(get_current_user)):
    return EXERCISES