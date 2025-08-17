from fastapi import FastAPI
from app.routes import item_routes

app = FastAPI(title="FastAPI CRUD Example")

# Health check
@app.get("/")
def home():
    return {"status": "ok"}

# Inclure le routeur
app.include_router(item_routes.router, prefix="/items", tags=["Items"])
