"""
Workflow Decision
Represent the Routing decision made by the LLM and returned by workflow router

Responsibilities:
- Store the selected workflow
- Store routing confidence
- Store the reason for selecting the workflow
"""

from dataclasses import dataclass

@dataclass
class WorkflowDecision:
    workflow: str
    confidence: str
    reason: str

    def display(self) -> None:
        """
        Display the workflow decision
        """

        print("====================Workflow Decision====================")
        print(f"Workflow: {self.workflow}")
        print(f"Confidence: {self.confidence}")
        print(f"Reason: {self.reason}")