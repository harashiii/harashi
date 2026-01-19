'use client';

import { useState } from 'react';
import { parseInvoice, writeToSheets } from '@/lib/api';
import { InvoiceData, ProcessingState } from '@/lib/types';

export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const [invoiceData, setInvoiceData] = useState<InvoiceData | null>(null);
  const [state, setState] = useState<ProcessingState>(ProcessingState.IDLE);
  const [error, setError] = useState<string | null>(null);
  const [successUrl, setSuccessUrl] = useState<string | null>(null);
  const [spreadsheetId, setSpreadsheetId] = useState<string>(
    process.env.NEXT_PUBLIC_SPREADSHEET_ID || ''
  );

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0];
    if (selectedFile) {
      if (selectedFile.type !== 'application/pdf') {
        setError('PDFファイルを選択してください');
        return;
      }
      setFile(selectedFile);
      setError(null);
      setInvoiceData(null);
      setSuccessUrl(null);
    }
  };

  const handleParse = async () => {
    if (!file) return;

    setState(ProcessingState.PARSING);
    setError(null);

    try {
      const result = await parseInvoice(file);

      if (result.success && result.data) {
        setInvoiceData(result.data);
        setState(ProcessingState.SUCCESS);
      } else {
        setError(result.error || 'PDF解析に失敗しました');
        setState(ProcessingState.ERROR);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : '予期しないエラーが発生しました');
      setState(ProcessingState.ERROR);
    }
  };

  const handleWriteToSheets = async () => {
    if (!invoiceData) return;

    if (!spreadsheetId) {
      setError('スプレッドシートIDを入力してください');
      return;
    }

    setState(ProcessingState.WRITING);
    setError(null);

    try {
      const result = await writeToSheets(invoiceData, spreadsheetId);

      if (result.success) {
        setSuccessUrl(result.spreadsheet_url || null);
        setState(ProcessingState.SUCCESS);
      } else {
        setError(result.error || 'Google Sheetsへの書き込みに失敗しました');
        setState(ProcessingState.ERROR);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : '予期しないエラーが発生しました');
      setState(ProcessingState.ERROR);
    }
  };

  const handleReset = () => {
    setFile(null);
    setInvoiceData(null);
    setState(ProcessingState.IDLE);
    setError(null);
    setSuccessUrl(null);
  };

  return (
    <main className="min-h-screen p-8 bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Harashi
          </h1>
          <p className="text-gray-600 mb-8">
            請求書自動入力システム
          </p>

          {/* スプレッドシートID入力 */}
          <div className="mb-6">
            <label
              htmlFor="spreadsheet-id"
              className="block text-sm font-medium text-gray-700 mb-2"
            >
              Google スプレッドシートID
            </label>
            <input
              id="spreadsheet-id"
              type="text"
              value={spreadsheetId}
              onChange={(e) => setSpreadsheetId(e.target.value)}
              placeholder="スプレッドシートのIDを入力"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
            <p className="mt-1 text-sm text-gray-500">
              スプレッドシートのURLから取得できます:
              https://docs.google.com/spreadsheets/d/
              <span className="font-mono text-blue-600">SPREADSHEET_ID</span>
              /edit
            </p>
          </div>

          {/* ファイルアップロード */}
          <div className="mb-6">
            <label
              htmlFor="file-upload"
              className="block text-sm font-medium text-gray-700 mb-2"
            >
              請求書PDF
            </label>
            <div className="flex items-center justify-center w-full">
              <label
                htmlFor="file-upload"
                className="flex flex-col items-center justify-center w-full h-32 border-2 border-gray-300 border-dashed rounded-lg cursor-pointer bg-gray-50 hover:bg-gray-100"
              >
                <div className="flex flex-col items-center justify-center pt-5 pb-6">
                  <svg
                    className="w-10 h-10 mb-3 text-gray-400"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                    />
                  </svg>
                  <p className="mb-2 text-sm text-gray-500">
                    <span className="font-semibold">クリックしてアップロード</span>
                  </p>
                  <p className="text-xs text-gray-500">PDF (最大10MB)</p>
                </div>
                <input
                  id="file-upload"
                  type="file"
                  className="hidden"
                  accept="application/pdf"
                  onChange={handleFileChange}
                />
              </label>
            </div>
            {file && (
              <p className="mt-2 text-sm text-gray-600">
                選択したファイル: <span className="font-medium">{file.name}</span>
              </p>
            )}
          </div>

          {/* エラー表示 */}
          {error && (
            <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
              <p className="text-red-800">{error}</p>
            </div>
          )}

          {/* 解析ボタン */}
          {file && !invoiceData && (
            <button
              onClick={handleParse}
              disabled={state === ProcessingState.PARSING}
              className="w-full bg-blue-600 text-white py-3 px-6 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
            >
              {state === ProcessingState.PARSING ? '解析中...' : 'PDF解析'}
            </button>
          )}

          {/* 抽出データ表示 */}
          {invoiceData && (
            <div className="mb-6 p-6 bg-gray-50 rounded-lg">
              <h2 className="text-lg font-semibold text-gray-800 mb-4">
                抽出データ
              </h2>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-gray-600">請求日:</span>
                  <span className="font-medium">
                    {invoiceData.invoice_date || '未検出'}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">請求元:</span>
                  <span className="font-medium">
                    {invoiceData.supplier || '未検出'}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">請求先:</span>
                  <span className="font-medium">
                    {invoiceData.customer || '未検出'}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">金額:</span>
                  <span className="font-medium text-lg">
                    {invoiceData.amount
                      ? `¥${invoiceData.amount.toLocaleString()}`
                      : '未検出'}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">請求書番号:</span>
                  <span className="font-medium">
                    {invoiceData.invoice_number || '未検出'}
                  </span>
                </div>
              </div>
            </div>
          )}

          {/* Google Sheets書き込みボタン */}
          {invoiceData && !successUrl && (
            <div className="flex gap-4">
              <button
                onClick={handleWriteToSheets}
                disabled={state === ProcessingState.WRITING}
                className="flex-1 bg-green-600 text-white py-3 px-6 rounded-lg font-medium hover:bg-green-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
              >
                {state === ProcessingState.WRITING
                  ? '書き込み中...'
                  : 'Google Sheetsに追加'}
              </button>
              <button
                onClick={handleReset}
                className="px-6 py-3 border border-gray-300 rounded-lg font-medium hover:bg-gray-50 transition-colors"
              >
                リセット
              </button>
            </div>
          )}

          {/* 成功メッセージ */}
          {successUrl && (
            <div className="p-6 bg-green-50 border border-green-200 rounded-lg">
              <h3 className="text-lg font-semibold text-green-800 mb-2">
                成功しました！
              </h3>
              <p className="text-green-700 mb-4">
                データをGoogle Sheetsに追加しました。
              </p>
              <div className="flex gap-4">
                <a
                  href={successUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex-1 bg-green-600 text-white py-3 px-6 rounded-lg font-medium hover:bg-green-700 text-center transition-colors"
                >
                  スプレッドシートを開く
                </a>
                <button
                  onClick={handleReset}
                  className="px-6 py-3 border border-gray-300 rounded-lg font-medium hover:bg-gray-50 transition-colors"
                >
                  別の請求書を処理
                </button>
              </div>
            </div>
          )}
        </div>

        {/* フッター */}
        <div className="mt-8 text-center text-gray-600">
          <p className="text-sm">
            Powered by Claude API & Google Sheets API
          </p>
        </div>
      </div>
    </main>
  );
}
