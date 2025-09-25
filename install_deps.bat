@echo off
cd /d "%~dp0"
echo Installing dependencies...
python --version
if errorlevel 1 (
    echo Python not found! Please install Python 3.7+
    pause
    exit /b 1
)
pip install -r requirements.txt
if errorlevel 1 (
    echo Installation failed!
    pause
    exit /b 1
)
echo Installation completed successfully!
pause