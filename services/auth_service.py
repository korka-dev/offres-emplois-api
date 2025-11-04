from fastapi import HTTPException

class AuthService:
    """Service pour gérer l'authentification admin"""
    
    ADMIN_PHONE = "777666733"
    ADMIN_PASSWORD = "Test"
    
    @staticmethod
    def verify_admin(telephone: str, password: str) -> dict:
        """Vérifier les identifiants admin"""
        if telephone == AuthService.ADMIN_PHONE and password == AuthService.ADMIN_PASSWORD:
            return {
                "success": True,
                "message": "Connexion réussie"
            }
        else:
            raise HTTPException(
                status_code=401,
                detail="Identifiants incorrects"
            )
