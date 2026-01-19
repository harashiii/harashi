"""
Google Sheets連携サービス
"""
import os
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from app.models.invoice import InvoiceData


class SheetsService:
    """Google Sheetsサービス"""

    SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

    def __init__(self):
        """初期化"""
        credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
        if not credentials_path:
            raise ValueError("GOOGLE_APPLICATION_CREDENTIALS が設定されていません")

        if not Path(credentials_path).exists():
            raise ValueError(f"認証情報ファイルが見つかりません: {credentials_path}")

        # 認証情報の読み込み
        self.credentials = service_account.Credentials.from_service_account_file(
            credentials_path, scopes=self.SCOPES
        )

        # Sheets APIクライアントの作成
        self.service = build("sheets", "v4", credentials=self.credentials)

    async def append_invoice(
        self,
        spreadsheet_id: str,
        sheet_name: str,
        invoice_data: InvoiceData,
    ) -> int:
        """
        請求書データをスプレッドシートに追加

        Args:
            spreadsheet_id: スプレッドシートID
            sheet_name: シート名
            invoice_data: 追加する請求書データ

        Returns:
            int: 追加された行番号
        """
        try:
            # シートが存在するか確認、なければ作成
            await self._ensure_sheet_exists(spreadsheet_id, sheet_name)

            # ヘッダー行が存在するか確認、なければ作成
            await self._ensure_headers(spreadsheet_id, sheet_name)

            # データ行を準備
            row = [
                invoice_data.invoice_date or "",
                invoice_data.supplier or "",
                invoice_data.customer or "",
                invoice_data.amount or "",
                invoice_data.invoice_number or "",
                datetime.now().isoformat(),  # 登録日時
            ]

            # データを追加
            range_name = f"{sheet_name}!A:F"
            body = {"values": [row]}

            result = (
                self.service.spreadsheets()
                .values()
                .append(
                    spreadsheetId=spreadsheet_id,
                    range=range_name,
                    valueInputOption="USER_ENTERED",
                    insertDataOption="INSERT_ROWS",
                    body=body,
                )
                .execute()
            )

            # 追加された行番号を取得
            updated_range = result.get("updates", {}).get("updatedRange", "")
            # 例: "請求書!A3:F3" から行番号を抽出
            if updated_range:
                row_number = int(updated_range.split("!")[1].split(":")[0][1:])
                return row_number

            return 0

        except HttpError as e:
            raise ValueError(f"Google Sheets APIエラー: {str(e)}")

    async def _ensure_sheet_exists(self, spreadsheet_id: str, sheet_name: str):
        """
        シートが存在することを確認、なければ作成

        Args:
            spreadsheet_id: スプレッドシートID
            sheet_name: シート名
        """
        try:
            # スプレッドシートのメタデータを取得
            spreadsheet = (
                self.service.spreadsheets()
                .get(spreadsheetId=spreadsheet_id)
                .execute()
            )

            # シート名のリストを取得
            sheets = spreadsheet.get("sheets", [])
            sheet_names = [sheet.get("properties", {}).get("title") for sheet in sheets]

            # シートが存在しない場合は作成
            if sheet_name not in sheet_names:
                request_body = {
                    "requests": [
                        {
                            "addSheet": {
                                "properties": {
                                    "title": sheet_name,
                                }
                            }
                        }
                    ]
                }

                self.service.spreadsheets().batchUpdate(
                    spreadsheetId=spreadsheet_id, body=request_body
                ).execute()

        except HttpError as e:
            raise ValueError(f"シートの確認/作成に失敗しました: {str(e)}")

    async def _ensure_headers(self, spreadsheet_id: str, sheet_name: str):
        """
        ヘッダー行が存在することを確認、なければ作成

        Args:
            spreadsheet_id: スプレッドシートID
            sheet_name: シート名
        """
        try:
            # 最初の行を取得
            range_name = f"{sheet_name}!A1:F1"
            result = (
                self.service.spreadsheets()
                .values()
                .get(spreadsheetId=spreadsheet_id, range=range_name)
                .execute()
            )

            values = result.get("values", [])

            # ヘッダーが存在しない場合は作成
            if not values:
                headers = [
                    "請求日",
                    "請求元",
                    "請求先",
                    "金額",
                    "請求書番号",
                    "登録日時",
                ]

                body = {"values": [headers]}

                self.service.spreadsheets().values().update(
                    spreadsheetId=spreadsheet_id,
                    range=range_name,
                    valueInputOption="RAW",
                    body=body,
                ).execute()

                # ヘッダー行を太字にする
                await self._format_header_row(spreadsheet_id, sheet_name)

        except HttpError as e:
            raise ValueError(f"ヘッダー行の確認/作成に失敗しました: {str(e)}")

    async def _format_header_row(self, spreadsheet_id: str, sheet_name: str):
        """
        ヘッダー行を太字にフォーマット

        Args:
            spreadsheet_id: スプレッドシートID
            sheet_name: シート名
        """
        try:
            # シートIDを取得
            spreadsheet = (
                self.service.spreadsheets()
                .get(spreadsheetId=spreadsheet_id)
                .execute()
            )
            sheets = spreadsheet.get("sheets", [])
            sheet_id = None

            for sheet in sheets:
                if sheet.get("properties", {}).get("title") == sheet_name:
                    sheet_id = sheet.get("properties", {}).get("sheetId")
                    break

            if sheet_id is None:
                return

            # ヘッダー行を太字にするリクエスト
            request_body = {
                "requests": [
                    {
                        "repeatCell": {
                            "range": {
                                "sheetId": sheet_id,
                                "startRowIndex": 0,
                                "endRowIndex": 1,
                            },
                            "cell": {
                                "userEnteredFormat": {
                                    "textFormat": {
                                        "bold": True,
                                    }
                                }
                            },
                            "fields": "userEnteredFormat.textFormat.bold",
                        }
                    }
                ]
            }

            self.service.spreadsheets().batchUpdate(
                spreadsheetId=spreadsheet_id, body=request_body
            ).execute()

        except HttpError as e:
            # フォーマットの失敗は致命的ではないので、ログに記録するだけ
            print(f"ヘッダー行のフォーマットに失敗しました: {str(e)}")
