#!/bin/bash
# Quick activation script for the virtual environment

source .venv/bin/activate
echo "✓ Virtual environment activated!"
echo "Python version: $(python --version)"
echo ""

# Load .env file if it exists and OPENAI_API_KEY is not already set
if [ -f .env ] && [ -z "$OPENAI_API_KEY" ]; then
    echo "✓ Loading environment variables from .env file..."
    export $(grep -v '^#' .env | xargs)
    echo "✓ Environment variables loaded!"
elif [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠ WARNING: OPENAI_API_KEY not set!"
    echo ""
    echo "To set up your environment:"
    echo "  1. Copy the template: cp env_template.txt .env"
    echo "  2. Edit .env and add your OpenAI API key"
    echo "  3. Run this script again, or export manually:"
    echo "     export OPENAI_API_KEY='your-key-here'"
else
    echo "✓ OPENAI_API_KEY is already set!"
fi

echo ""
echo "Ready to run: python crewai_assignment.py"

