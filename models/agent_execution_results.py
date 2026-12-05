"""
Agent Execution Result
Represent the execution details of AI agent

Responsibilities:
- Store execution status
- Store retry attempts
- Store execution duration
- Store any execution error
- Display execution summary
"""
from typing import Optional
from dataclasses import dataclass

@dataclass
class AgentExecutionResult:
    """
    Stores the execution details of an AI agent.
    """
    agent_name: str
    attempts: int
    status: str
    execution_time: float
    error_message: Optional[str] = None

    def display(self) -> None:
        """
        Display the execution details of the AI agents.
        """
        print(f"Agent: {self.agent_name}")
        print(f"Attempts: {self.attempts}")
        print(f"status: {self.status}")
        print(f"Execution Time: {self.execution_time:.2f} seconds")
        if self.error_message:
            print(f"Error Message: {self.error_message}")
        print("="*40)
