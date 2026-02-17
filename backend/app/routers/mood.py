from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from app.db.models import Mood, User
from app.db.schemas import MoodCreate, MoodOut
from app.routers.auth import get_current_user


router = APIRouter(prefix="/mood", tags=["mood"])


@router.post("/", response_model=MoodOut)
async def log_mood(mood: MoodCreate, db: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    db_mood = Mood(**mood.dict(), user_id=current_user.id)
    db.add(db_mood)
    await db.commit()
    await db.refresh(db_mood)
    return db_mood


@router.get("/", response_model=list[MoodOut])
async def get_moods(db: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Mood).filter(Mood.user_id == current_user.id))
    return result.scalars().all()