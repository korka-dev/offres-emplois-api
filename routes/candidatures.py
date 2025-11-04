from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import Response
from typing import List
import base64
from models.schemas import CandidatureResponse, UpdateStatut
from services.candidature_service import CandidatureService

router = APIRouter(prefix="/api/candidatures", tags=["Candidatures"])

@router.post("", response_model=dict)
async def create_candidature(
    nom_complet: str = Form(...),
    telephone: str = Form(...),
    email: str = Form(...),
    adresse: str = Form(...),
    type_offre: str = Form(...),
    cv: UploadFile = File(...)
):
    """Créer une nouvelle candidature"""
    cv_content = await cv.read()
    return await CandidatureService.create_candidature(
        nom_complet, telephone, email, adresse, type_offre, cv_content
    )

@router.get("", response_model=List[CandidatureResponse])
def get_candidatures():
    """Récupérer toutes les candidatures"""
    return CandidatureService.get_all_candidatures()

@router.put("/{candidature_id}/statut")
async def update_candidature_statut(candidature_id: int, update: UpdateStatut):
    """Mettre à jour le statut d'une candidature"""
    return await CandidatureService.update_statut(candidature_id, update.statut)

@router.get("/{candidature_id}/cv")
def view_cv(candidature_id: int):
    """Visualiser le CV d'une candidature"""
    cv_data = CandidatureService.get_cv(candidature_id)
    
    # Décoder le base64 en bytes
    cv_bytes = base64.b64decode(cv_data['cv_base64'])
    
    # Retourner le PDF avec le bon Content-Type
    return Response(
        content=cv_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"inline; filename={cv_data['filename']}"
        }
    )
