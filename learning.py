from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.api.deps import get_db, get_current_active_user
from app.models.learning import Course
from app.schemas.extra import CourseSchema
from app.ml.job_recommender import job_recommender

router = APIRouter()

@router.get("/courses", response_model=list[CourseSchema])
async def get_courses(
    db: AsyncSession = Depends(get_db),
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    result = await db.execute(select(Course))
    return result.scalars().all()

@router.get("/recommendations")
async def get_job_recommendations(
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    # Mock user experience and skills
    user_skills = ["Python", "FastAPI"]
    user_experience = 3
    return job_recommender.recommend(user_skills, user_experience)
