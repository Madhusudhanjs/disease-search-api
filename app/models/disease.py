from pydantic import BaseModel
from typing import List

class DiseaseResponse(BaseModel):
    disease: str
    description: str
    medicines: List[str]
    severity: str
