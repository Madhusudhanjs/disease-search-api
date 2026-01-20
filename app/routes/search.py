from fastapi import APIRouter, Query, HTTPException
from typing import List

from app.models.disease import DiseaseResponse

from app.services.disease_service import search_diseases


router = APIRouter()

@router.get("/search", response_model=List[DiseaseResponse])
def search(q: str = Query(..., min_length=1)):
    results = search_diseases(q)

    if not results:
        raise HTTPException(status_code=404, detail="No diseases found")

    return results