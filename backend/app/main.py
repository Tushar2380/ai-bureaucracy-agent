from fastapi import FastAPI
from sqlalchemy import text
from app.core.database import engine

from app.auth.router import router as auth_router
from app.modules.citizen_vault.router import router as citizen_vault_router
from app.modules.scheme_intelligence.router import router as scheme_intelligence_router
from app.modules.document_services.router import router as document_services_router
from app.modules.ai_case_worker.router import router as ai_case_worker_router

app = FastAPI(title="AI Bureaucracy Agent")

app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(citizen_vault_router, prefix="/api/documents", tags=["Citizen Vault"])
app.include_router(scheme_intelligence_router, prefix="/api/schemes", tags=["Scheme Intelligence"])
app.include_router(document_services_router, prefix="/api/document-services", tags=["Document Services"])
app.include_router(ai_case_worker_router, prefix="/api/ai", tags=["AI Case Worker"])

@app.get("/")
def read_root():
    return {"message": "Backend is working!"}

@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"database": "connected successfully!"}