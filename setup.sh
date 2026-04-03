#!/bin/bash

echo "🚀 Starting setup for Auto-Scraper API..."

# Check if python3 is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Error: python3 could not be found. Please install Python 3."
    exit 1
fi

# Check if pip3 is installed
if ! command -v pip3 &> /dev/null
then
    echo "❌ Error: pip3 could not be found. Please install pip for Python 3."
    exit 1
fi

echo "📦 Installing Python dependencies from requirements.txt..."
pip3 install -r requirements.txt

echo "🌐 Installing Playwright Chromium browser..."
python3 -m playwright install chromium

echo "✅ Setup complete! You can now run the server with: python3 main.py"
