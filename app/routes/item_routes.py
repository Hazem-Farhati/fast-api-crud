from fastapi import APIRouter
from typing import List
from app.models.item_model import ItemIn, ItemOut
from app.services import item_service

router = APIRouter()  # <- PAS de prefix ici

@router.post("/", response_model=ItemOut)
def create_item(item: ItemIn):
    return item_service.create_item(item)

@router.get("/", response_model=List[ItemOut])
def get_items():
    return item_service.get_all_items()

@router.get("/{item_id}", response_model=ItemOut)
def get_item(item_id: str):
    return item_service.get_item_by_id(item_id)

@router.put("/{item_id}", response_model=ItemOut)
def update_item(item_id: str, item: ItemIn):
    return item_service.update_item(item_id, item)

@router.delete("/{item_id}")
def delete_item(item_id: str):
    return item_service.delete_item(item_id)
