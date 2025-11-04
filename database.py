import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import HTTPException
import os

from dotenv import load_dotenv
load_dotenv()  

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL manquante. Ajoute-la dans ton fichier .env")

def get_db_connection():
    """Obtenir une connexion à la base de données PostgreSQL"""
    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur de connexion à la base de données: {str(e)}"
        )

def get_cursor(conn):
    """Obtenir un curseur avec RealDictCursor"""
    return conn.cursor(cursor_factory=RealDictCursor)
