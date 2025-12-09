from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from web.html import router as web_router
from web.api import router as api_router   # API 모듈 분리

app = FastAPI(title="INGREDIENT.DEV MVP")

# 정적 파일 연결
app.mount("/static", StaticFiles(directory="static"), name="static")

# <<<<<(핵심) 라우터 포함>>>>>
app.include_router(web_router)               # SSR 화면
app.include_router(api_router, prefix="/api") # API는 prefix 붙여 관리

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
