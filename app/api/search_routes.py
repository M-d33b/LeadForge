from fastapi import APIRouter
from app.models.search import SearchRequest
from app.services.search_service import SearchService

router = APIRouter()

service = SearchService()


@router.post("/search")
def search(data: SearchRequest):
    return service.search(data.query)