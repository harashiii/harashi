"""
請求書データモデル
"""
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field


class InvoiceData(BaseModel):
    """請求書から抽出されたデータ"""

    invoice_date: Optional[str] = Field(
        None,
        description="請求日（YYYY-MM-DD形式）",
    )
    amount: Optional[float] = Field(
        None,
        description="合計金額",
    )
    supplier: Optional[str] = Field(
        None,
        description="請求元の会社名",
    )
    customer: Optional[str] = Field(
        None,
        description="請求先の会社名",
    )
    invoice_number: Optional[str] = Field(
        None,
        description="請求書番号",
    )
    raw_text: Optional[str] = Field(
        None,
        description="抽出された生テキスト（デバッグ用）",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "invoice_date": "2026-01-15",
                "amount": 108000.0,
                "supplier": "株式会社サンプル",
                "customer": "株式会社クライアント",
                "invoice_number": "INV-2026-001",
            }
        }


class ParseResponse(BaseModel):
    """PDF解析レスポンス"""

    success: bool = Field(
        ...,
        description="処理が成功したかどうか",
    )
    data: Optional[InvoiceData] = Field(
        None,
        description="抽出されたデータ",
    )
    error: Optional[str] = Field(
        None,
        description="エラーメッセージ",
    )


class SheetsWriteRequest(BaseModel):
    """Google Sheetsへの書き込みリクエスト"""

    invoice_data: InvoiceData = Field(
        ...,
        description="書き込む請求書データ",
    )
    spreadsheet_id: Optional[str] = Field(
        None,
        description="スプレッドシートID（省略時は環境変数から取得）",
    )
    sheet_name: str = Field(
        "請求書",
        description="シート名",
    )


class SheetsWriteResponse(BaseModel):
    """Google Sheets書き込みレスポンス"""

    success: bool = Field(
        ...,
        description="書き込みが成功したかどうか",
    )
    row_number: Optional[int] = Field(
        None,
        description="追加された行番号",
    )
    spreadsheet_url: Optional[str] = Field(
        None,
        description="スプレッドシートのURL",
    )
    error: Optional[str] = Field(
        None,
        description="エラーメッセージ",
    )
