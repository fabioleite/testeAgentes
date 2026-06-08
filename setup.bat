@echo off
REM Setup script for multi-agent system (Windows)

echo.
echo 🔧 Multi-Agent System Setup
echo ============================
echo.

REM Check if venv exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo 🚀 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -q -r requirements.txt
echo ✓ Dependencies installed

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ✓ .env file created - Please add your ANTHROPIC_API_KEY
) else (
    echo ✓ .env file already exists
)

echo.
echo ✨ Setup complete!
echo.
echo 📚 Quick Start:
echo   - Interactive mode:  python src/main.py
echo   - List agents:       python src/main.py --list
echo   - Send message:      python src/main.py --agent general --message "Hello"
echo.
echo 🧪 Try examples:
echo   - Single agent:      python examples/example_single_agent.py
echo   - Multi-agent:       python examples/example_multi_agent.py
echo.
pause
