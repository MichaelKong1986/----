@echo off
cd /d "%~dp0"
echo Starting Math Generator...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found! Please install Python 3.7+
    pause
    exit /b 1
)
python -c "import reportlab, PyPDF2" >nul 2>&1
if errorlevel 1 (
    echo Dependencies not installed! Please run install_deps.bat first
    pause
    exit /b 1
)
python math_generator.py
if errorlevel 1 (
    echo Program failed to start!
    pause
)