from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health():
    return {
        "status": "ok",
        "message": "LeadForge API is healthy"
    }


@router.get("/about")
def about():
    return {
        "project": "LeadForge",
        "version": "1.0.0",
        "developer": "Mohamed"
    }