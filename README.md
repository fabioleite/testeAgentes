# Multi-Agent System with Anthropic

A comprehensive Python CLI application for building and orchestrating multiple AI agents powered by Anthropic's Claude API.

## Features

- ✨ **Multiple Specialized Agents** - Create agents with specific roles and capabilities
- 🛠️ **Tool Use (Function Calling)** - Agents can call tools to accomplish tasks
- 💭 **Extended Reasoning** - Support for Claude's reasoning models
- 🤝 **Multi-Agent Collaboration** - Multiple agents working together
- 🔄 **Agentic Loops** - Automatic tool use iteration and refinement
- 💾 **Conversation History** - Maintain context across multiple interactions
- 🎯 **CLI Interface** - Easy-to-use command-line interface

## Project Structure

```
.
├── config/                 # Configuration management
│   ├── __init__.py
│   └── settings.py        # Settings and environment variables
├── agents/                # Agent implementations
│   ├── __init__.py
│   └── base_agent.py      # Base agent class
├── tools/                 # Tool definitions and implementations
│   ├── __init__.py
│   └── base_tools.py      # Available tools for agents
├── src/                   # Main application
│   └── main.py           # CLI interface
├── examples/             # Usage examples
│   ├── example_single_agent.py
│   └── example_multi_agent.py
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
└── README.md            # This file
```

## Installation

### 1. Clone or Create Project

```bash
cd c:\Users\Nutes\OneDrive\Documentos\UEPB\teste de agentes
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

### Interactive Mode

Start an interactive session with an agent:

```bash
# Use the general-purpose agent (default)
python src/main.py

# Use a specific agent
python src/main.py --agent analyst

# Or
python src/main.py --agent researcher
```

### Single Message Mode

Send a single message to an agent:

```bash
python src/main.py --agent general --message "What is 5 + 3?"
```

### List Available Agents

```bash
python src/main.py --list
```

## Available Agents

### General Purpose Agent
- **Role**: General-purpose assistant
- **Tools**: Calculator, Search, Data Access
- **Use Case**: General queries and tasks

### Analyst Agent
- **Role**: Data analysis and insights
- **Tools**: Calculator, Data Access
- **Use Case**: Analyzing data and providing insights

### Researcher Agent
- **Role**: Research and information gathering
- **Tools**: Search
- **Use Case**: Researching topics and gathering information

## Available Tools

### Calculator
Performs mathematical operations:
- `add` - Addition
- `subtract` - Subtraction
- `multiply` - Multiplication
- `divide` - Division

### Search Information
Searches for information on topics (placeholder implementation).

### Get Current Data
Retrieves current system data and status.

## Creating Custom Agents

Create a new agent by extending `BaseAgent`:

```python
from agents.base_agent import BaseAgent

# Create a custom agent
my_agent = BaseAgent(
    name="My Custom Agent",
    role="A specialized agent for my use case",
    system_prompt="Custom system prompt describing the agent's behavior",
    tools=["calculator", "search_information"],
    max_iterations=10
)

# Use the agent
response = my_agent.chat("Your message here")
print(response)
```

## Adding Custom Tools

1. Define your tool function in `tools/base_tools.py`
2. Add the tool to the `TOOLS_REGISTRY`
3. Assign the tool to agents that should have access to it

Example:

```python
def my_custom_tool(param1: str, param2: int) -> str:
    """Tool description."""
    # Implementation
    return result

TOOLS_REGISTRY["my_tool"] = ToolDefinition(
    name="my_tool",
    description="Description of my tool",
    input_schema={
        "type": "object",
        "properties": {
            "param1": {"type": "string"},
            "param2": {"type": "integer"}
        },
        "required": ["param1", "param2"]
    }
)
```

## Examples

### Example 1: Single Agent with Tool Use
```bash
python examples/example_single_agent.py
```

### Example 2: Multiple Agents Collaborating
```bash
python examples/example_multi_agent.py
```

## Configuration

Edit `config/settings.py` or `.env` to configure:

- `ANTHROPIC_API_KEY` - Your Anthropic API key (required)
- `MODEL` - Claude model to use (default: claude-3-5-sonnet-20241022)
- `MAX_TOKENS` - Maximum tokens per response (default: 4096)
- `TEMPERATURE` - Response creativity (0-1, default: 0.7)
- `LOG_LEVEL` - Logging level (default: INFO)
- `DEBUG` - Debug mode (default: False)

## Requirements

- Python 3.8+
- anthropic >= 0.25.0
- python-dotenv >= 1.0.0
- pydantic >= 2.0.0
- pydantic-settings >= 2.0.0

## API Reference

### BaseAgent Class

#### Methods

- `__init__(name, role, system_prompt, tools, max_iterations)` - Initialize an agent
- `chat(user_message)` - Send a message to the agent
- `reset_conversation()` - Clear conversation history
- `get_conversation_history()` - Get all messages in the conversation
- `get_available_tools()` - Get list of available tools
- `process_tool_call(tool_name, tool_input)` - Execute a tool

## Troubleshooting

### "ANTHROPIC_API_KEY not found"
Make sure you've created a `.env` file and added your API key:
```
ANTHROPIC_API_KEY=your_key_here
```

### "Tool not found"
Ensure the tool is registered in `TOOLS_REGISTRY` and assigned to the agent.

### Rate Limiting
If you hit rate limits, add delays between requests or use a different model with lower token usage.

## Resources

- [Anthropic Documentation](https://docs.anthropic.com)
- [Claude API Reference](https://docs.anthropic.com/en/api/messages)
- [Tool Use Guide](https://docs.anthropic.com/en/docs/build-a-system-prompt-for-claude#use-xml-tags-for-examples)

## License

This project is provided as-is for educational purposes.
