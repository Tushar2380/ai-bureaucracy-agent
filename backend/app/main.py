from fastapi import FastAPI
from sqlalchemy import text
from app.core.database import engine

app = FastAPI(title="AI Bureaucracy Agent")

@app.get("/")
def read_root():
    return {"message": "Backend is working!"}

@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"database": "connected successfully!"}