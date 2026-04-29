# FOOOCUS COMPLETE AUTO-FIX SCRIPT
# Run this in PowerShell as Administrator in your Fooocus folder

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Fooocus Gradio Fix Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Define paths
$fooocusPath = "C:\GENERATOR IMAGE\Fooocus"
$envPath = "$fooocusPath\fooocus_env"
$pythonExe = "$envPath\Scripts\python.exe"
$pipExe = "$envPath\Scripts\pip.exe"

# Check if Fooocus exists
if (-not (Test-Path $fooocusPath)) {
    Write-Host "ERROR: Fooocus not found at $fooocusPath" -ForegroundColor Red
    exit 1
}

Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
& $pythonExe --version

Write-Host "`n[2/5] Uninstalling problematic packages..." -ForegroundColor Yellow
& $pipExe uninstall -y gradio gradio-client jinja2 fastapi starlette uvicorn anyio pydantic pydantic-core httpx httpcore h11 2>&1 | Out-Null

Write-Host "[✓] Uninstall complete" -ForegroundColor Green

Write-Host "`n[3/5] Installing compatible versions..." -ForegroundColor Yellow
Write-Host "  - Installing Gradio 3.41.2 stack..." -ForegroundColor Cyan
& $pipExe install jinja2==3.1.4 gradio==3.41.2 gradio-client==0.5.0 --quiet
Write-Host "  - Installing compatible FastAPI/Starlette stack..." -ForegroundColor Cyan
& $pipExe install fastapi==0.104.1 starlette==0.27.0 uvicorn==0.24.0.post1 --quiet
Write-Host "  - Installing compatible HTTP packages..." -ForegroundColor Cyan
& $pipExe install httpx==0.27.0 httpcore==1.0.9 h11==0.16.0 --quiet
Write-Host "  - Installing Pydantic..." -ForegroundColor Cyan
& $pipExe install pydantic==1.10.18 pydantic-core --quiet

Write-Host "[✓] Installation complete" -ForegroundColor Green

Write-Host "`n[4/5] Clearing cache..." -ForegroundColor Yellow
$tempDir = "$env:LOCALAPPDATA\Temp\fooocus"
if (Test-Path $tempDir) {
    Remove-Item -Path $tempDir -Recurse -Force -ErrorAction SilentlyContinue
    Write-Host "[✓] Cache cleared: $tempDir" -ForegroundColor Green
} else {
    Write-Host "[✓] No cache directory found (this is fine)" -ForegroundColor Green
}

Write-Host "`n[5/5] Verification..." -ForegroundColor Yellow
& $pipExe list | findstr /i "gradio jinja2 fastapi starlette"

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "FIX COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Now run Fooocus with:" -ForegroundColor Cyan
Write-Host "  python entry_with_update.py --share" -ForegroundColor White
Write-Host ""
