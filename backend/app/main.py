"""
Harashi - 請求書自動入力システム
FastAPI バックエンドアプリケーション
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv

from app.api import invoice, health

# 環境変数の読み込み
load_dotenv()

# FastAPIアプリケーションの作成
app = FastAPI(
    title="Harashi API",
    description="請求書自動入力システム API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS設定
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ルーターの登録
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(invoice.router, prefix="/api/invoice", tags=["invoice"])


@app.get("/")
async def root():
    """ルートエンドポイント"""
    return {
        "message": "Harashi API - 請求書自動入力システム",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """グローバル例外ハンドラー"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": str(exc),
        },
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
