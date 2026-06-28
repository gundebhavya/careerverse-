from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.deps import get_db, get_current_active_user
from app.models.extra import Analytics

router = APIRouter()

@router.get("/my-activity")
async def get_my_activity(
    db: AsyncSession = Depends(get_db),
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    result = await db.execute(
        select(Analytics).where(Analytics.user_id == current_user.id).order_by(Analytics.created_at.desc())
    )
    activities = result.scalars().all()
    return activities
