@echo off
setlocal

cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
  call "%~dp0setup_env.bat"
  if errorlevel 1 exit /b 1
)

".venv\Scripts\python.exe" "%~dp0lazy_typer.py"
