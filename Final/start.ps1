# SmartCare AI - One-Click Local Launcher (Windows PowerShell)
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Starting SmartCare AI Backend (FastAPI on http://127.0.0.1:8000)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\backend'; .\.venv\Scripts\uvicorn.exe main:app --reload --host 127.0.0.1 --port 8000"

Write-Host "Starting SmartCare AI Frontend (Vite on http://127.0.0.1:5173)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\frontend'; npm run dev -- --host 127.0.0.1 --port 5173"

Write-Host "Both servers launched! Open http://127.0.0.1:5173/ in your browser." -ForegroundColor Yellow
