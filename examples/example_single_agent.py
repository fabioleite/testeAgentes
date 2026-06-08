"""
Example: Using a single agent with tool use.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent


def main():
    """Run a simple agent interaction example."""
    
    # Create an agent that can perform calculations
    calculator_agent = BaseAgent(
        name="Calculator Agent",
        role="Perform mathematical calculations and provide results",
        system_prompt="You are a calculator assistant. When asked math questions, use the calculator tool to compute accurate results.",
        tools=["calculator"],
        max_iterations=5
    )
    
    # Simple conversation
    print("Example: Single Agent with Tool Use")
    print("=" * 50)
    
    messages = [
        "What is 15 + 27?",
        "Now multiply the result by 3",
        "What is 100 divided by 4?"
    ]
    
    for msg in messages:
        print(f"\nUser: {msg}")
        response = calculator_agent.chat(msg)
        print(f"Agent: {response}")


if __name__ == "__main__":
    main()
