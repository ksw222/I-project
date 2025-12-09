from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")
router = APIRouter()

# 1) 홈
@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# 2) 제품 페이지
@router.get("/products", response_class=HTMLResponse)
async def products_page(request: Request):
    return templates.TemplateResponse("product.html", {"request": request})


# 3) 성분 페이지
@router.get("/ingredients/search", response_class=HTMLResponse)
async def ingredients_page(request: Request):
    return templates.TemplateResponse("ingredients.html", {"request": request})


# 4) 비교하기 페이지
@router.get("/compare", response_class=HTMLResponse)
async def compare_page(request: Request):
    return templates.TemplateResponse("compare.html", {"request": request})


# 5) 브랜드 스토리
@router.get("/stories/brand", response_class=HTMLResponse)
async def brand_story_page(request: Request):
    return templates.TemplateResponse("brand_story.html", {"request": request})
