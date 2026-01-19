"""
請求書処理 API
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import os
import shutil
from pathlib import Path

from app.models.invoice import (
    ParseResponse,
    SheetsWriteRequest,
    SheetsWriteResponse,
)
from app.services.pdf_parser import PDFParser
from app.services.sheets_service import SheetsService

router = APIRouter()

# アップロードディレクトリの作成
UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "uploads"))
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/parse", response_model=ParseResponse)
async def parse_invoice(file: UploadFile = File(...)):
    """
    PDF請求書を解析してデータを抽出

    Args:
        file: アップロードされたPDFファイル

    Returns:
        ParseResponse: 抽出されたデータ
    """
    # ファイルタイプの検証
    if not file.content_type == "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="PDFファイルのみサポートしています",
        )

    # ファイルサイズの検証
    max_size = int(os.getenv("MAX_FILE_SIZE", 10485760))  # 10MB
    file.file.seek(0, 2)  # ファイル末尾に移動
    file_size = file.file.tell()
    file.file.seek(0)  # ファイル先頭に戻す

    if file_size > max_size:
        raise HTTPException(
            status_code=400,
            detail=f"ファイルサイズが大きすぎます。最大{max_size // 1048576}MBまでです。",
        )

    # 一時ファイルとして保存
    temp_path = UPLOAD_DIR / file.filename
    try:
        with temp_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # PDFを解析
        parser = PDFParser()
        invoice_data = await parser.parse_pdf(str(temp_path))

        return ParseResponse(
            success=True,
            data=invoice_data,
        )

    except Exception as e:
        return ParseResponse(
            success=False,
            error=f"PDF解析中にエラーが発生しました: {str(e)}",
        )

    finally:
        # 一時ファイルの削除
        if temp_path.exists():
            temp_path.unlink()


@router.post("/write-to-sheets", response_model=SheetsWriteResponse)
async def write_to_sheets(request: SheetsWriteRequest):
    """
    抽出したデータをGoogle Sheetsに書き込む

    Args:
        request: 書き込みリクエスト

    Returns:
        SheetsWriteResponse: 書き込み結果
    """
    try:
        sheets_service = SheetsService()

        # スプレッドシートIDの取得
        spreadsheet_id = request.spreadsheet_id or os.getenv("SPREADSHEET_ID")
        if not spreadsheet_id:
            raise ValueError("スプレッドシートIDが指定されていません")

        # データを書き込む
        row_number = await sheets_service.append_invoice(
            spreadsheet_id=spreadsheet_id,
            sheet_name=request.sheet_name,
            invoice_data=request.invoice_data,
        )

        # スプレッドシートのURL
        url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"

        return SheetsWriteResponse(
            success=True,
            row_number=row_number,
            spreadsheet_url=url,
        )

    except Exception as e:
        return SheetsWriteResponse(
            success=False,
            error=f"Google Sheetsへの書き込み中にエラーが発生しました: {str(e)}",
        )


@router.post("/process", response_model=SheetsWriteResponse)
async def process_invoice(
    file: UploadFile = File(...),
    spreadsheet_id: str = None,
    sheet_name: str = "請求書",
):
    """
    PDF解析とGoogle Sheets書き込みを一度に実行

    Args:
        file: アップロードされたPDFファイル
        spreadsheet_id: スプレッドシートID（省略可）
        sheet_name: シート名

    Returns:
        SheetsWriteResponse: 処理結果
    """
    # PDFを解析
    parse_result = await parse_invoice(file)

    if not parse_result.success or not parse_result.data:
        return SheetsWriteResponse(
            success=False,
            error=parse_result.error or "PDFの解析に失敗しました",
        )

    # Google Sheetsに書き込み
    write_request = SheetsWriteRequest(
        invoice_data=parse_result.data,
        spreadsheet_id=spreadsheet_id,
        sheet_name=sheet_name,
    )

    return await write_to_sheets(write_request)
