from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Ingredient Compare MVP")

# 정적/템플릿
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# --- 데모 데이터 (MVP) ---
TOP8 = [
    {
        "id": 1, "brand": "DERMALAB",
        "name": "센텔라 시카 크림",
        "badges": ["안전성 A", "진정", "보습"],
        "meta": "주요 성분: 마데카소사이드, 판테놀",
        "price_sale": "19,900원", "price_orig": "24,900원", "rate": "20%",
        "skins": ["all", "sensitive"]
    },
    {
        "id": 2, "brand": "BARRIER+",
        "name": "세라마이드 바리어 로션",
        "badges": ["안전성 A", "장벽", "보습"],
        "meta": "주요 성분: Ceramide NP, 콜레스테롤",
        "price_sale": "21,900원", "price_orig": "27,900원", "rate": "22%",
        "skins": ["all", "dry", "sensitive"]
    },
    {
        "id": 3, "brand": "VITA B3",
        "name": "나이아신아마이드 에센스",
        "badges": ["안전성 A", "미백", "피지"],
        "meta": "주요 성분: Niacinamide, 아데노신",
        "price_sale": "17,500원", "price_orig": "21,000원", "rate": "17%",
        "skins": ["all", "oily", "combo"]
    },
    {
        "id": 4, "brand": "CALMING",
        "name": "판테놀 수딩 젤",
        "badges": ["안전성 A", "진정"],
        "meta": "주요 성분: 판테놀 5%",
        "price_sale": "12,900원", "price_orig": "15,900원", "rate": "19%",
        "skins": ["all", "sensitive"]
    },
    {
        "id": 5, "brand": "SEBO CONTROL",
        "name": "징크 PCA 토너",
        "badges": ["안전성 A", "피지", "모공"],
        "meta": "주요 성분: Zinc PCA, 판테놀",
        "price_sale": "13,500원", "price_orig": "16,900원", "rate": "20%",
        "skins": ["all", "oily", "sensitive"]
    },
    {
        "id": 6, "brand": "PLANT OIL",
        "name": "스쿠알란 오일",
        "badges": ["안전성 A", "보습"],
        "meta": "주요 성분: 식물성 Squalane",
        "price_sale": "22,000원", "price_orig": "27,500원", "rate": "20%",
        "skins": ["all", "dry"]
    },
    {
        "id": 7, "brand": "GENTLE ACID",
        "name": "PHA 토너 (글루코노락톤)",
        "badges": ["안전성 A", "각질케어(순한)"],
        "meta": "주요 성분: Gluconolactone",
        "price_sale": "14,900원", "price_orig": "18,900원", "rate": "21%",
        "skins": ["all", "combo"]
    },
    {
        "id": 8, "brand": "CICA+",
        "name": "마데카소사이드 앰플",
        "badges": ["안전성 A", "진정", "장벽"],
        "meta": "주요 성분: Madecassoside 0.1%",
        "price_sale": "18,900원", "price_orig": "23,900원", "rate": "21%",
        "skins": ["all", "sensitive"]
    },
]

HOT_INGS = [
    {"label": "레티놀", "tag": "주름·탄력"},
    {"label": "판테놀", "tag": "진정·보습"},
    {"label": "센텔라", "tag": "시카·회복"},
]

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/top8")
async def api_top8():
    return {"items": TOP8}

@app.get("/api/hot-ingredients")
async def api_hot_ings():
    return {"items": HOT_INGS}
