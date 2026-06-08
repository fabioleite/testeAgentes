#!/bin/bash
# Setup script for multi-agent system

echo "🔧 Multi-Agent System Setup"
echo "============================"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "🚀 Activating virtual environment..."
source venv/Scripts/activate 2>/dev/null || source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created - Please add your ANTHROPIC_API_KEY"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "📚 Quick Start:"
echo "  - Interactive mode:  python src/main.py"
echo "  - List agents:       python src/main.py --list"
echo "  - Send message:      python src/main.py --agent general --message \"Hello\""
echo ""
echo "🧪 Try examples:"
echo "  - Single agent:      python examples/example_single_agent.py"
echo "  - Multi-agent:       python examples/example_multi_agent.py"
echo ""
