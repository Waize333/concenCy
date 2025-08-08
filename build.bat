@echo off
REM Build script for Focus Timer on Windows

echo 🚀 Building Focus Timer Application...

REM Check if virtual environment exists
if not exist "concen" (
    echo ❌ Virtual environment 'concen' not found!
    echo Please run: python -m venv concen
    pause
    exit /b 1
)

REM Activate virtual environment
echo 📦 Activating virtual environment...
call concen\Scripts\activate.bat

REM Install/upgrade dependencies
echo 📥 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Clean previous builds
echo 🧹 Cleaning previous builds...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Build the application
echo 🔨 Building application with PyInstaller...
pyinstaller focus-timer.spec

REM Check if build was successful
if exist dist (
    echo ✅ Build successful!
    echo 📁 Application built in: dist\
    
    REM Show what was created
    dir dist
    
    echo.
    echo 🪟 Windows Build Complete!
    echo    → Executable: dist\Focus-Timer.exe
    echo    → Double-click to run or execute from command line
    echo.
    echo 📦 To distribute:
    echo    → Zip the contents of dist\ folder
    echo    → Share the zip file with users
    
) else (
    echo ❌ Build failed! Check the output above for errors.
    pause
    exit /b 1
)

pause
