#!/bin/bash
# Build script for Fruit Ninja - creates standalone executable

echo "========================================"
echo "  Building Fruit Ninja Executable"
echo "========================================"
echo

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo
echo "Installing dependencies..."
pip install -r requirements.txt

# Build with PyInstaller
echo
echo "Building executable with PyInstaller..."
pyinstaller fruit_ninja.spec --clean

echo
echo "========================================"
echo "  Build Complete!"
echo "========================================"
echo
echo "Executable created in: dist/FruitNinja"
echo
