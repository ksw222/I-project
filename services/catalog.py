# services/catalog.py
# 지금은 데모 데이터를 반환하지만,
# 추후 PostgreSQL 연동 시 이 파일의 함수 내부만 DB 쿼리로 바꾸면 됩니다.

from typing import List, Dict, Optional # 이거 옛날에 쓰던거임
from data.demo import TOP8, HOT_INGS

async def get_top8(skin: Optional[str] = None) -> List[Dict]:
    items = TOP8
    if skin and skin != "all":
        items = [it for it in items if (skin in it["skins"])]
    return items

async def get_hot_ingredients() -> List[Dict]:
    return HOT_INGS
