from bson import ObjectId
from fastapi import HTTPException
from app.models.item_model import ItemOut

def serialize(doc) -> ItemOut:
    """ يحول وثيقة Mongo إلى ItemOut """
    return ItemOut(
        id=str(doc["_id"]),
        name=doc["name"],
        description=doc.get("description")
    )

def ensure_object_id(id_str: str) -> ObjectId:
    """ يتحقق من صحة ObjectId """
    try:
        return ObjectId(id_str)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId format")
