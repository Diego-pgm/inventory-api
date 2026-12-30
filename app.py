from utils import get_items
from fastapi import FastAPI #type: ignore

app = FastAPI()

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "inventory-api"
    }

@app.get("/all")
async def get_all():
    return get_items()