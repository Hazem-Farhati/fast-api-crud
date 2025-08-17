from fastapi import HTTPException
from app.db.database import collection
from app.models.item_model import ItemIn
from app.utils.helpers import serialize, ensure_object_id

def create_item(item: ItemIn):
    result = collection.insert_one(item.dict())
    new_item = collection.find_one({"_id": result.inserted_id})
    return serialize(new_item)

def get_all_items():
    docs = collection.find()
    return [serialize(d) for d in docs]

def get_item_by_id(item_id: str):
    oid = ensure_object_id(item_id)
    doc = collection.find_one({"_id": oid})
    if not doc:
        raise HTTPException(status_code=404, detail="Item not found")
    return serialize(doc)

def update_item(item_id: str, item: ItemIn):
    oid = ensure_object_id(item_id)
    
    # Crée un dict avec seulement les champs non-None
    update_data = {k: v for k, v in item.dict().items() if v is not None}
    
    result = collection.update_one({"_id": oid}, {"$set": update_data})
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    
    updated = collection.find_one({"_id": oid})
    return serialize(updated)

def delete_item(item_id: str):
    oid = ensure_object_id(item_id)
    result = collection.delete_one({"_id": oid})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"status": "deleted", "id": item_id}
