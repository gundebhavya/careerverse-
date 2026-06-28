from fastapi import APIRouter, Depends, HTTPException
from typing import Any
from app.api.deps import get_current_active_user
from app.models.user import RoleEnum

router = APIRouter()

def check_admin(user: Any = Depends(get_current_active_user)):
    if user.role != RoleEnum.ADMIN:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return user

@router.get("/dashboard")
async def get_admin_dashboard(admin: Any = Depends(check_admin)):
    return {"message": "Welcome to the admin dashboard", "active_users": 42, "total_jobs": 15}
