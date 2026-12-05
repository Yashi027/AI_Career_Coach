"""
Workflow registry
Maintains all workflows supported by AI Career Coach

Responsubilities:
- Register all avilable workflows
- Retrieve workflow by name
- Validate workflow existence
- Display all registered workflows
"""

from typing import Dict, List

class WorkflowRegistry:
    "Stores and manage all workflows"
    def __init__(self):
        self.workflows: Dict[str, List[str | List[str]]] = {
            "roadmap": 
            ["planner", 
             ["researcher", "project", "certification"], 
             "writer", 
             "reviewer"
             ],
            "certification": ["researcher", "writer"],
            "project": ["researcher","writer"],
            "review": ["reviewer"]
        }

    def get_workflow(self, workflow_name: str) -> List[str]:
        """
        Retrieve a workflow
        Returns ordered list of agent names
        """
        workflow_name = workflow_name.lower()
        if workflow_name not in self.workflows:
            raise ValueError(f"Workflow '{workflow_name}' does not exist.")
        return self.workflows[workflow_name]

    def workflow_exists(self, workflow_name: str) -> bool:
        """
        Check if workflow exists
        """
        return workflow_name.lower() in self.workflows

    def get_available_workflows(self) -> List[str]:
        """
        Return all registered workflow names
        """
        return list(self.workflows.keys())

    def register_workflow(self, workflow_name: str, agents: List[str]):
        """
        Register a new workflow
        args:
        workflow_name: name of the the workflow
        agents: ordered list of agent names
        """
        workflow_name = workflow_name.lower()
        if self.workflow_exists(workflow_name):
            raise ValueError(f"Workflow {workflow_name} already exists.")
        self.workflows[workflow_name] = agents

    def display(self) -> None:
        """
        Display all registered workflows
        """
        print("Registered Workflows:")
        for workflow_name, agents in self.workflows.items():
            print(f"- {workflow_name}: {', '.join(agents)}")

