# EmploiDirect Backend API

API Backend FastAPI pour la plateforme EmploiDirect - Gestion des candidatures d'emploi.

## Architecture

Le backend suit une architecture en couches modulaire :

\`\`\`
backend/
├── main.py                 # Point d'entrée de l'application
├── database.py             # Configuration de la base de données
├── models/
│   └── schemas.py          # Modèles Pydantic pour validation
├── services/
│   ├── candidature_service.py  # Logique métier des candidatures
│   ├── email_service.py        # Service d'envoi d'emails
│   └── auth_service.py         # Service d'authentification
└── routes/
    ├── candidatures.py     # Endpoints des candidatures
    └── auth.py             # Endpoints d'authentification
\`\`\`

## Installation

1. Installer les dépendances :
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. Configurer les variables d'environnement (optionnel, des valeurs par défaut sont fournies) :
\`\`\`bash
cp .env.example .env
# Éditer .env avec vos valeurs
\`\`\`

3. Créer les tables de la base de données :
- Exécuter le script SQL `scripts/01-create-tables.sql` sur votre base de données PostgreSQL

## Démarrage

\`\`\`bash
# Depuis le dossier backend
python main.py

# Ou avec uvicorn directement
uvicorn main:app --reload --host 0.0.0.0 --port 8000
\`\`\`

L'API sera accessible sur `http://localhost:8000`

## Documentation API

Une fois le serveur démarré, accédez à :
- Documentation interactive (Swagger) : `http://localhost:8000/docs`
- Documentation alternative (ReDoc) : `http://localhost:8000/redoc`

## Endpoints Principaux

### Candidatures
- `POST /api/candidatures` - Créer une candidature
- `GET /api/candidatures` - Récupérer toutes les candidatures
- `PUT /api/candidatures/{id}/statut` - Mettre à jour le statut
- `GET /api/candidatures/{id}/cv` - Télécharger un CV

### Authentification
- `POST /api/admin/login` - Connexion administrateur

### Santé
- `GET /health` - Vérifier l'état du serveur

## Configuration Frontend

Le frontend Next.js doit être configuré pour pointer vers cette API :

\`\`\`env
NEXT_PUBLIC_API_URL=http://localhost:8000
\`\`\`

## Technologies

- **FastAPI** - Framework web moderne et rapide
- **PostgreSQL** - Base de données relationnelle
- **Pydantic** - Validation des données
- **Brevo (Sendinblue)** - Service d'envoi d'emails
- **psycopg2** - Driver PostgreSQL
- **httpx** - Client HTTP asynchrone

## Sécurité

- CORS configuré pour accepter les requêtes du frontend
- Validation des données avec Pydantic
- Gestion des erreurs avec messages appropriés
- Authentification admin avec identifiants sécurisés

## Développement

Pour contribuer au développement :

1. Suivre l'architecture en couches existante
2. Ajouter les tests unitaires pour les nouvelles fonctionnalités
3. Documenter les nouveaux endpoints
4. Respecter les conventions de nommage Python (PEP 8)
