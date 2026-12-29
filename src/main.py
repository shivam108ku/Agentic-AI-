from fastapi import FastAPI

from src.data import menu_items
from src.models import MenuResponse

app = FastAPI(title="My Point", description="Read Only")


@app.get("/")
def root():
    return {"message": "Welcome Back"}


@app.get("/menu", response_model=MenuResponse)
def get_menu():
    return {
        "status": "success",
        "count": len(menu_items),
        "items": menu_items,
    }
