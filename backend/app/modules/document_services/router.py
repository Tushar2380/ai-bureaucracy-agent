from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def document_services_health():
    return {"module": "Document Services", "status": "ready for Dev 2"}