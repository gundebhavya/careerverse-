from typing import Any
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.deps import get_current_active_user
from app.ml.interview_engine import interview_engine

router = APIRouter()

class GenerateQuestionsRequest(BaseModel):
    role: str
    focus_areas: list[str]

class EvaluateAnswerRequest(BaseModel):
    question: str
    answer: str

@router.post("/generate-questions")
async def generate_questions(
    request: GenerateQuestionsRequest,
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    return interview_engine.generate_questions(request.role, request.focus_areas)

@router.post("/evaluate-answer")
async def evaluate_answer(
    request: EvaluateAnswerRequest,
    current_user: Any = Depends(get_current_active_user)
) -> Any:
    return interview_engine.evaluate_answer(request.question, request.answer)
