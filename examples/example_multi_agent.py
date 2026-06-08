"""
Example: Multiple agents collaborating to solve a complex task.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent


def main():
    """Run a multi-agent collaboration example."""
    
    # Create specialized agents
    analyst = BaseAgent(
        name="Analyst",
        role="Analyze problems and extract key information",
        system_prompt="You are a data analyst. Break down problems into components and analyze them systematically.",
        tools=["calculator"],
        max_iterations=3
    )
    
    researcher = BaseAgent(
        name="Researcher",
        role="Research and gather relevant information",
        system_prompt="You are a researcher. Gather comprehensive information about topics.",
        tools=["search_information"],
        max_iterations=3
    )
    
    print("Example: Multi-Agent Collaboration")
    print("=" * 50)
    print()
    
    # Task: Analyze a complex problem
    task = """
    We need to analyze the growth potential of a new product. 
    Our initial investment is $10,000 and we project 15% monthly growth. 
    What would the investment value be after 12 months?
    """
    
    print(f"Task: {task}")
    print()
    
    # Step 1: Analyst breaks down the problem
    print("=" * 50)
    print("Step 1: Analyst Phase")
    print("=" * 50)
    response = analyst.chat(task)
    print(f"Analyst: {response}")
    print()
    
    # Step 2: Researcher gathers information
    print("=" * 50)
    print("Step 2: Researcher Phase")
    print("=" * 50)
    research_prompt = "Search for information about investment growth calculations and compound interest."
    response = researcher.chat(research_prompt)
    print(f"Researcher: {response}")
    print()
    
    # Step 3: Analyst performs calculations
    print("=" * 50)
    print("Step 3: Calculation Phase")
    print("=" * 50)
    calc_prompt = """
    Based on the analysis, calculate:
    - Investment after 1 month (15% growth)
    - Investment after 6 months
    - Investment after 12 months
    Starting with $10,000
    """
    response = analyst.chat(calc_prompt)
    print(f"Analyst (Calculations): {response}")
    print()


if __name__ == "__main__":
    main()
