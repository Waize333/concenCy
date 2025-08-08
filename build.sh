#!/bin/bash

# Build script for Focus Timer
# This script will create executables for the current platform

echo "🚀 Building Focus Timer Application..."

# Check if virtual environment exists
if [ ! -d "concen" ]; then
    echo "❌ Virtual environment 'concen' not found!"
    echo "Please run: python -m venv concen"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source concen/bin/activate

# Install/upgrade dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build/
rm -rf dist/

# Build the application
echo "🔨 Building application with PyInstaller..."
pyinstaller focus-timer.spec

# Check if build was successful
if [ -d "dist" ]; then
    echo "✅ Build successful!"
    echo "📁 Application built in: dist/"
    
    # Show what was created
    ls -la dist/
    
    # Platform-specific instructions
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo ""
        echo "🍎 macOS Build Complete!"
        echo "   → Application: dist/Focus-Timer.app"
        echo "   → You can drag Focus-Timer.app to Applications folder"
        echo "   → Or run: cp -r dist/Focus-Timer.app /Applications/"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo ""
        echo "🐧 Linux Build Complete!"
        echo "   → Executable: dist/Focus-Timer"
        echo "   → Make executable: chmod +x dist/Focus-Timer"
        echo "   → Run: ./dist/Focus-Timer"
    elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
        echo ""
        echo "🪟 Windows Build Complete!"
        echo "   → Executable: dist/Focus-Timer.exe"
        echo "   → Double-click to run or execute from command line"
    fi
    
    echo ""
    echo "📦 To distribute:"
    echo "   → Zip the contents of dist/ folder"
    echo "   → Share the zip file with users"
    
else
    echo "❌ Build failed! Check the output above for errors."
    exit 1
fi
