# main.py
from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services.catalog import get_top8, get_hot_ingredients

app = FastAPI(title="Ingredient Compare MVP")

# 정적 파일 & 템플릿 경로
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# --- SSR: 첫 화면을 서버가 렌더 (Jinja) ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request, skin: str | None = Query(None)):
    """
    첫 화면: top8과 인기 성분을 템플릿에 주입해 즉시 렌더.
    - skin 쿼리(예: ?skin=sensitive) 수용
    """
    top8 = await get_top8(skin)                 # 목록(이미지 경로 포함)
    hot = await get_hot_ingredients()           # 필요시 상단/사이드 노출용
    ctx = {"request": request, "top8": top8, "hot": hot, "skin": skin or "all"}
    return templates.TemplateResponse("index.html", ctx)


# --- API: 프론트에서 동적 갱신용(AJAX) ---
@app.get("/api/top8")
async def api_top8(skin: str | None = Query(None)):
    items = await get_top8(skin)
    return {"items": items}

@app.get("/api/hot-ingredients")
async def api_hot_ings():
    items = await get_hot_ingredients()
    return {"items": items}


# (로컬 실행 편의)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
