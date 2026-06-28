from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from app.api.deps import get_current_active_user, get_db
from app.ml.career_twin import career_twin
from app.ml.skill_gap import skill_gap_analyzer
from app.ml.salary_predictor import salary_predictor

router = APIRouter()

class SkillGapRequest(BaseModel):
    current_skills: list[str]
    target_role: str

@router.get("/twin")
async def get_career_twin(
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    # Normally we'd fetch user skills from DB
    mock_skills = ["Python", "SQL"]
    return career_twin.find_twin(mock_skills)

@router.post("/skill-gap")
async def analyze_skill_gap(
    request: SkillGapRequest,
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    return skill_gap_analyzer.analyze(request.current_skills, request.target_role)

@router.get("/salary-prediction")
async def predict_salary(
    role: str,
    experience_years: int,
    location: str,
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    return salary_predictor.predict(role, experience_years, location)
