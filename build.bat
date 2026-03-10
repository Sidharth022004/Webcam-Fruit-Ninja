@echo off
REM Build script for Fruit Ninja - creates standalone executable

echo ========================================
echo   Building Fruit Ninja Executable
echo ========================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt

REM Build with PyInstaller
echo.
echo Building executable with PyInstaller...
pyinstaller fruit_ninja.spec --clean

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo Executable created in: dist\FruitNinja.exe
echo.
pause
