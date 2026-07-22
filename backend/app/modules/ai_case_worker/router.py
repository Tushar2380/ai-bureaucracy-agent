from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def ai_case_worker_health():
    return {"module": "AI Case Worker", "status": "ready for Dev 3"}