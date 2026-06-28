from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.deps import get_db, get_current_active_user
from app.models.company_mentor import Mentor
from app.schemas.extra import MentorSchema

router = APIRouter()

@router.get("/", response_model=list[MentorSchema])
async def get_mentors(
    db: AsyncSession = Depends(get_db),
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    result = await db.execute(select(Mentor))
    return result.scalars().all()
