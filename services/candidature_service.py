from fastapi import HTTPException
from typing import List
import base64
from database import get_db_connection, get_cursor
from models.schemas import CandidatureResponse
from services.email_service import send_confirmation_email, send_acceptance_email, send_rejection_email

class CandidatureService:
    """Service pour gérer les candidatures"""
    
    @staticmethod
    async def create_candidature(
        nom_complet: str,
        telephone: str,
        email: str,
        adresse: str,
        type_offre: str,
        cv_content: bytes
    ) -> dict:
        """Créer une nouvelle candidature"""
        conn = get_db_connection()
        cur = get_cursor(conn)
        
        try:
            # Vérifier si le numéro de téléphone existe déjà
            cur.execute(
                "SELECT id FROM candidatures WHERE telephone = %s",
                (telephone,)
            )
            existing = cur.fetchone()
            
            if existing:
                raise HTTPException(
                    status_code=400,
                    detail="Vous avez déjà postulé avec ce numéro de téléphone"
                )
            
            # Encoder le CV en base64
            cv_base64 = base64.b64encode(cv_content).decode('utf-8')
            
            # Insérer la candidature
            cur.execute(
                """
                INSERT INTO candidatures (nom_complet, telephone, email, adresse, type_offre, cv_url, statut)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id
                """,
                (nom_complet, telephone, email, adresse, type_offre, cv_base64, 'en_attente')
            )
            
            candidature_id = cur.fetchone()['id']
            conn.commit()
            
            # Envoyer l'email de confirmation
            await send_confirmation_email(email, nom_complet, telephone, adresse, type_offre)
            
            return {
                "success": True,
                "message": "Candidature soumise avec succès",
                "id": candidature_id
            }
            
        except HTTPException:
            raise
        except Exception as e:
            conn.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"Erreur lors de la création de la candidature: {str(e)}"
            )
        finally:
            cur.close()
            conn.close()
    
    @staticmethod
    def get_all_candidatures() -> List[CandidatureResponse]:
        """Récupérer toutes les candidatures"""
        conn = get_db_connection()
        cur = get_cursor(conn)
        
        try:
            cur.execute(
                """
                SELECT id, nom_complet, telephone, email, adresse, type_offre, cv_url, statut, created_at
                FROM candidatures
                ORDER BY created_at DESC
                """
            )
            candidatures = cur.fetchall()
            return candidatures
            
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Erreur lors de la récupération des candidatures: {str(e)}"
            )
        finally:
            cur.close()
            conn.close()
    
    @staticmethod
    async def update_statut(candidature_id: int, statut: str) -> dict:
        """Mettre à jour le statut d'une candidature"""
        conn = get_db_connection()
        cur = get_cursor(conn)
        
        try:
            # Récupérer les informations de la candidature
            cur.execute(
                "SELECT nom_complet, email, type_offre FROM candidatures WHERE id = %s",
                (candidature_id,)
            )
            candidature = cur.fetchone()
            
            if not candidature:
                raise HTTPException(status_code=404, detail="Candidature non trouvée")
            
            # Mettre à jour le statut
            cur.execute(
                "UPDATE candidatures SET statut = %s WHERE id = %s",
                (statut, candidature_id)
            )
            conn.commit()
            
            # Envoyer l'email de notification
            if statut == 'accepte':
                await send_acceptance_email(
                    candidature['email'],
                    candidature['nom_complet'],
                    candidature['type_offre']
                )
            elif statut == 'rejete':
                await send_rejection_email(
                    candidature['email'],
                    candidature['nom_complet'],
                    candidature['type_offre']
                )
            
            return {
                "success": True,
                "message": f"Candidature {statut}e avec succès"
            }
            
        except HTTPException:
            raise
        except Exception as e:
            conn.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"Erreur lors de la mise à jour: {str(e)}"
            )
        finally:
            cur.close()
            conn.close()
    
    @staticmethod
    def get_cv(candidature_id: int) -> dict:
        """Récupérer le CV d'une candidature"""
        conn = get_db_connection()
        cur = get_cursor(conn)
        
        try:
            cur.execute(
                "SELECT cv_url, nom_complet FROM candidatures WHERE id = %s",
                (candidature_id,)
            )
            result = cur.fetchone()
            
            if not result or not result['cv_url']:
                raise HTTPException(status_code=404, detail="CV non trouvé")
            
            return {
                "cv_base64": result['cv_url'],
                "filename": f"CV_{result['nom_complet']}.pdf"
            }
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Erreur lors du téléchargement: {str(e)}"
            )
        finally:
            cur.close()
            conn.close()
