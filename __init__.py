from fastapi import APIRouter
from app.api import auth, users, jobs, resumes, career, learning, interview, portfolio, admin, mentor, recruiter, analytics

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
api_router.include_router(resumes.router, prefix="/resumes", tags=["resumes"])
api_router.include_router(career.router, prefix="/career", tags=["career"])
api_router.include_router(learning.router, prefix="/learning", tags=["learning"])
api_router.include_router(interview.router, prefix="/interview", tags=["interview"])
api_router.include_router(portfolio.router, prefix="/portfolio", tags=["portfolio"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
api_router.include_router(mentor.router, prefix="/mentor", tags=["mentor"])
api_router.include_router(recruiter.router, prefix="/recruiter", tags=["recruiter"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
