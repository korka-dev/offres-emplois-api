import httpx
from fastapi import HTTPException
import os
from dotenv import load_dotenv
load_dotenv()  

SENDINBLUE_API_KEY = os.getenv("SENDINBLUE_API_KEY")
if not SENDINBLUE_API_KEY:
    raise RuntimeError("La clé API Sendinblue est manquante. Ajoute-la dans ton fichier .env")

async def send_email(to_email: str, to_name: str, subject: str, html_content: str):
    """Envoyer un email via Brevo (Sendinblue)"""
    url = "https://api.brevo.com/v3/smtp/email"
    headers = {
        "accept": "application/json",
        "api-key": SENDINBLUE_API_KEY,
        "content-type": "application/json"
    }
    
    payload = {
        "sender": {"name": "EmploiDirect", "email": "diallo30amadoukorka@gmail.com"},
        "to": [{"email": to_email, "name": to_name}],
        "subject": subject,
        "htmlContent": html_content
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=payload, headers=headers)
        if response.status_code not in [200, 201]:
            raise HTTPException(
                status_code=500,
                detail="Erreur lors de l'envoi de l'email"
            )

async def send_confirmation_email(email: str, nom: str, telephone: str, adresse: str, type_offre: str):
    """Envoyer un email de confirmation de candidature"""
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #2563eb;">Confirmation de candidature - EmploiDirect</h2>
                <p>Bonjour <strong>{nom}</strong>,</p>
                <p>Nous avons bien reçu votre candidature. Voici un récapitulatif de vos informations :</p>
                <div style="background-color: #f3f4f6; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <p><strong>Nom complet :</strong> {nom}</p>
                    <p><strong>Téléphone :</strong> {telephone}</p>
                    <p><strong>Email :</strong> {email}</p>
                    <p><strong>Adresse :</strong> {adresse}</p>
                    <p><strong>Type d'offre :</strong> {type_offre}</p>
                </div>
                <p style="color: #16a34a; font-weight: bold;">✓ Votre candidature a été soumise avec succès !</p>
                <p>Nous examinerons votre dossier et vous contacterons prochainement.</p>
                <p>Cordialement,<br>L'équipe EmploiDirect</p>
            </div>
        </body>
    </html>
    """
    
    await send_email(email, nom, "Confirmation de votre candidature", html_content)

async def send_acceptance_email(email: str, nom: str, type_offre: str):
    """Envoyer un email d'acceptation de candidature"""
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #16a34a;">Félicitations ! Votre candidature a été acceptée</h2>
                <p>Bonjour <strong>{nom}</strong>,</p>
                <p>Nous avons le plaisir de vous informer que votre candidature pour le poste de <strong>{type_offre}</strong> a été acceptée.</p>
                <div style="background-color: #dcfce7; padding: 15px; border-radius: 5px; margin: 20px 0; border-left: 4px solid #16a34a;">
                    <p style="color: #16a34a; font-weight: bold; font-size: 18px;">✓ CANDIDATURE ACCEPTÉE</p>
                </div>
                <p>Nous vous contacterons très prochainement pour discuter des prochaines étapes.</p>
                <p>Cordialement,<br>L'équipe EmploiDirect</p>
            </div>
        </body>
    </html>
    """
    
    await send_email(email, nom, "Candidature acceptée - EmploiDirect", html_content)

async def send_rejection_email(email: str, nom: str, type_offre: str):
    """Envoyer un email de rejet de candidature"""
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #dc2626;">Réponse à votre candidature</h2>
                <p>Bonjour <strong>{nom}</strong>,</p>
                <p>Nous vous remercions pour l'intérêt que vous avez porté au poste de <strong>{type_offre}</strong>.</p>
                <div style="background-color: #fee2e2; padding: 15px; border-radius: 5px; margin: 20px 0; border-left: 4px solid #dc2626;">
                    <p>Après examen attentif de votre dossier, nous regrettons de vous informer que nous ne pouvons pas donner suite à votre candidature pour le moment.</p>
                </div>
                <p>Nous vous encourageons à postuler à nouveau pour d'autres opportunités qui correspondent à votre profil.</p>
                <p>Nous vous souhaitons beaucoup de succès dans vos recherches.</p>
                <p>Cordialement,<br>L'équipe EmploiDirect</p>
            </div>
        </body>
    </html>
    """
    
    await send_email(email, nom, "Réponse à votre candidature - EmploiDirect", html_content)
