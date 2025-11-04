from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import candidatures, auth

app = FastAPI(
    title="EmploiDirect API",
    description="API Backend pour la plateforme EmploiDirect",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifier les domaines autorisés
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enregistrement des routes
app.include_router(candidatures.router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {
        "message": "API EmploiDirect - Backend FastAPI",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
