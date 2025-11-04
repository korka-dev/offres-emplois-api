from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class CandidatureCreate(BaseModel):
    nom_complet: str
    telephone: str
    email: EmailStr
    adresse: str
    type_offre: str

class CandidatureResponse(BaseModel):
    id: int
    nom_complet: str
    telephone: str
    email: str
    adresse: str
    type_offre: str
    cv_url: Optional[str]
    statut: str
    created_at: datetime

class UpdateStatut(BaseModel):
    statut: str  # 'accepte' ou 'rejete'

class AdminLogin(BaseModel):
    telephone: str
    password: str

class EmailRequest(BaseModel):
    to_email: str
    to_name: str
    subject: str
    html_content: str
