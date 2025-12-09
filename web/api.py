from fastapi import APIRouter, Query
from services.catalog import get_top8, get_hot_ingredients

router = APIRouter()

@router.get("/top8")
async def api_top8(skin: str | None = Query(None)):
    return {"items": await get_top8(skin)}

@router.get("/hot-ingredients")
async def api_hot_ingredients():
    return {"items": await get_hot_ingredients()}
