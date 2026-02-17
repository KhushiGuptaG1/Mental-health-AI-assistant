from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from app.db.models import Chat, User
from app.db.schemas import ChatCreate, ChatOut
from app.routers.auth import get_current_user
from app.nlp.prompts import process_chat_message


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=ChatOut)
async def send_message(chat: ChatCreate, db: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    response = await process_chat_message(chat.message, current_user.id)
    db_chat = Chat(message=chat.message, response=response, user_id=current_user.id)
    db.add(db_chat)
    await db.commit()
    await db.refresh(db_chat)
    return db_chat


@router.get("/", response_model=list[ChatOut])
async def get_chat_history(db: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Chat).filter(Chat.user_id == current_user.id))
    return result.scalars().all()