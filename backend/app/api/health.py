"""
ヘルスチェック API
"""
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    ヘルスチェックエンドポイント
    システムの稼働状態を確認
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Harashi Invoice Processing API",
    }


@router.get("/version")
async def version():
    """
    バージョン情報エンドポイント
    """
    return {
        "version": "1.0.0",
        "api_version": "v1",
    }
