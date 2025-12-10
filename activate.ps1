# Quick activation script for FastAPI Auth project
# Usage: Just run .\activate.ps1 from project root

$venvPath = Join-Path $PSScriptRoot "venv\Scripts\Activate.ps1"

if (Test-Path $venvPath) {
    Write-Host "🚀 Activating virtual environment..." -ForegroundColor Green
    & $venvPath
    Write-Host "✅ Virtual environment activated!" -ForegroundColor Green
    Write-Host "📍 Project: FastAPI Auth" -ForegroundColor Cyan
    Write-Host ""
} else {
    Write-Host "❌ Virtual environment not found at: $venvPath" -ForegroundColor Red
    Write-Host "💡 Run: python -m venv venv" -ForegroundColor Yellow
}
