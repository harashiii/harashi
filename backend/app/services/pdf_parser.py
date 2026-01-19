"""
PDF解析サービス
Claude APIを使用して請求書PDFからデータを抽出
"""
import os
import base64
from pathlib import Path
from typing import Optional
import anthropic
from pdf2image import convert_from_path
from io import BytesIO
from PIL import Image

from app.models.invoice import InvoiceData


class PDFParser:
    """PDF請求書パーサー"""

    def __init__(self):
        """初期化"""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY が設定されていません")

        self.client = anthropic.Anthropic(api_key=api_key)

    async def parse_pdf(self, pdf_path: str) -> InvoiceData:
        """
        PDFファイルを解析して請求書データを抽出

        Args:
            pdf_path: PDFファイルのパス

        Returns:
            InvoiceData: 抽出された請求書データ
        """
        # PDFを画像に変換（最初のページのみ）
        images = convert_from_path(pdf_path, first_page=1, last_page=1)

        if not images:
            raise ValueError("PDFから画像を生成できませんでした")

        # 画像をbase64エンコード
        image_data = self._image_to_base64(images[0])

        # Claude APIで画像を解析
        invoice_data = await self._extract_with_claude(image_data)

        return invoice_data

    def _image_to_base64(self, image: Image.Image) -> str:
        """
        PIL Imageをbase64文字列に変換

        Args:
            image: PIL Image オブジェクト

        Returns:
            str: base64エンコードされた画像データ
        """
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        img_bytes = buffered.getvalue()
        return base64.b64encode(img_bytes).decode("utf-8")

    async def _extract_with_claude(self, image_base64: str) -> InvoiceData:
        """
        Claude APIを使用して画像から請求書データを抽出

        Args:
            image_base64: base64エンコードされた画像データ

        Returns:
            InvoiceData: 抽出された請求書データ
        """
        prompt = """
この画像は日本語の請求書です。以下の情報を抽出してください。

抽出する情報:
1. 請求日（invoice_date）: YYYY-MM-DD形式で
2. 合計金額（amount）: 数値のみ（カンマなし）
3. 請求元の会社名（supplier）: 請求書を発行した会社
4. 請求先の会社名（customer）: 請求を受ける会社
5. 請求書番号（invoice_number）: もしあれば

以下のJSON形式で回答してください。情報が見つからない場合はnullを設定してください:

{
  "invoice_date": "YYYY-MM-DD",
  "amount": 金額（数値）,
  "supplier": "請求元会社名",
  "customer": "請求先会社名",
  "invoice_number": "請求書番号"
}

JSONのみを返してください。他の説明は不要です。
"""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": "image/png",
                                    "data": image_base64,
                                },
                            },
                            {
                                "type": "text",
                                "text": prompt,
                            },
                        ],
                    }
                ],
            )

            # レスポンスからテキストを取得
            response_text = message.content[0].text

            # JSONをパース
            import json

            data = json.loads(response_text)

            # InvoiceDataモデルに変換
            return InvoiceData(
                invoice_date=data.get("invoice_date"),
                amount=data.get("amount"),
                supplier=data.get("supplier"),
                customer=data.get("customer"),
                invoice_number=data.get("invoice_number"),
                raw_text=response_text,
            )

        except Exception as e:
            raise ValueError(f"Claude APIでのデータ抽出に失敗しました: {str(e)}")
