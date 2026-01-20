from fastapi import FastAPI
from app.routes.search import router as search_router

app = FastAPI(title="Disease Search API")

app.include_router(search_router)

@app.get("/")
def health_check():
    return {"status": "API is running"}
