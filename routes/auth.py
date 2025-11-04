from fastapi import APIRouter
from models.schemas import AdminLogin
from services.auth_service import AuthService

router = APIRouter(prefix="/api/admin", tags=["Authentication"])

@router.post("/login")
def admin_login(credentials: AdminLogin):
    """Connexion administrateur"""
    return AuthService.verify_admin(credentials.telephone, credentials.password)
