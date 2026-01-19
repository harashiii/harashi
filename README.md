# Harashi - 請求書自動入力システム

PDF形式の請求書を自動的に解析し、Google Sheetsにデータを入力するWebアプリケーションです。

## 機能

- 📄 PDF請求書のアップロード
- 🤖 AI（Claude API）による自動データ抽出
  - 請求日
  - 合計金額
  - 請求元/請求先の会社名
- 📊 Google Sheetsへの自動入力
- 🌐 使いやすいWebインターフェース

## 技術スタック

### バックエンド
- **Python 3.11+**
- **FastAPI** - 高速なWeb API フレームワーク
- **Anthropic Claude API** - AI による請求書データ抽出
- **Google Sheets API** - スプレッドシート連携
- **pdf2image** - PDF処理

### フロントエンド
- **Next.js 14** - React フレームワーク
- **TypeScript** - 型安全な開発
- **Tailwind CSS** - スタイリング

## セットアップ

### 前提条件

- Python 3.11以上
- Node.js 18以上
- Google Cloud アカウント
- Anthropic API キー

### バックエンドのセットアップ

1. Python仮想環境の作成と有効化:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# または
venv\Scripts\activate  # Windows
```

2. 依存関係のインストール:
```bash
pip install -r requirements.txt
```

3. 環境変数の設定:
```bash
cp .env.example .env
# .env ファイルを編集して必要な情報を入力
```

必要な環境変数:
- `ANTHROPIC_API_KEY`: Anthropic Claude API キー
- `GOOGLE_APPLICATION_CREDENTIALS`: Google サービスアカウントキーのパス

4. サーバーの起動:
```bash
uvicorn app.main:app --reload
```

API は http://localhost:8000 で起動します。

### フロントエンドのセットアップ

1. 依存関係のインストール:
```bash
cd frontend
npm install
```

2. 環境変数の設定:
```bash
cp .env.local.example .env.local
# .env.local ファイルを編集
```

3. 開発サーバーの起動:
```bash
npm run dev
```

アプリは http://localhost:3000 で起動します。

## Google Sheets API の設定

1. [Google Cloud Console](https://console.cloud.google.com/) でプロジェクトを作成
2. Google Sheets API を有効化
3. サービスアカウントを作成し、JSONキーをダウンロード
4. JSONキーを `backend/service-account-key.json` として保存
5. スプレッドシートをサービスアカウントのメールアドレスと共有

## Anthropic API の設定

1. [Anthropic Console](https://console.anthropic.com/) でアカウントを作成
2. API キーを取得
3. `.env` ファイルの `ANTHROPIC_API_KEY` に設定

## 使い方

1. Webブラウザで http://localhost:3000 を開く
2. 「PDFをアップロード」ボタンをクリック
3. 請求書PDFファイルを選択
4. 自動的にデータが抽出され、確認画面が表示される
5. 内容を確認して「Google Sheetsに追加」ボタンをクリック
6. 指定したGoogle Sheetsにデータが追加される

## API ドキュメント

バックエンドサーバー起動後、以下のURLでAPIドキュメントを確認できます:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## プロジェクト構造

```
harashi/
├── backend/              # Python FastAPI バックエンド
│   ├── app/
│   │   ├── api/          # APIエンドポイント
│   │   ├── services/     # ビジネスロジック
│   │   ├── models/       # データモデル
│   │   ├── utils/        # ユーティリティ関数
│   │   └── main.py       # FastAPIアプリケーション
│   ├── requirements.txt  # Python依存関係
│   └── .env.example      # 環境変数サンプル
├── frontend/             # Next.js フロントエンド
│   ├── src/
│   │   ├── app/          # Next.js App Router
│   │   ├── components/   # Reactコンポーネント
│   │   └── lib/          # ユーティリティ
│   ├── package.json
│   └── .env.local.example
├── docs/                 # ドキュメント
├── scripts/              # ユーティリティスクリプト
├── CLAUDE.md             # AI アシスタント向けガイド
└── README.md             # このファイル
```

## 開発

### バックエンド開発

```bash
cd backend
# テストの実行
pytest

# コードフォーマット
black app/
isort app/

# リンター
flake8 app/
```

### フロントエンド開発

```bash
cd frontend
# テストの実行
npm test

# リンター
npm run lint

# ビルド
npm run build
```

## トラブルシューティング

### PDF処理エラー

Poppler がインストールされていない場合、PDF処理でエラーが発生します:

```bash
# Ubuntu/Debian
sudo apt-get install poppler-utils

# macOS
brew install poppler

# Windows
# https://github.com/oschwartz10612/poppler-windows/releases/ からダウンロード
```

### Google Sheets API エラー

- サービスアカウントのメールアドレスとスプレッドシートが共有されているか確認
- Google Sheets API が有効化されているか確認
- サービスアカウントキーのパスが正しいか確認

## ライセンス

MIT

## 貢献

プルリクエストを歓迎します。大きな変更の場合は、まずissueを開いて変更内容を議論してください。

## サポート

質問や問題がある場合は、GitHub Issuesで報告してください。
