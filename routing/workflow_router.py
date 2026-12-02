"""
Workflow Router
Uses Gemini to intelligently select the most appropriate workflow.
"""

from services.gemini_service import GeminiService
from routing.workflow_registry import WorkflowRegistry
from models.workflow_decision import WorkflowDecision

from google.genai import types


class WorkflowRouter:
    """
    LLM-powered workflow router.
    Gemini analyzes the user's request and selects
    the most appropriate workflow.
    """

    def __init__(
        self,
        gemini_service: GeminiService,
        workflow_registry: WorkflowRegistry
    ):
        self.gemini_service = gemini_service
        self.workflow_registry = workflow_registry

    def route(self, user_query: str) -> WorkflowDecision:

        prompt = self.build_prompt(user_query)

        response = self.gemini_service.generate_response(
            prompt=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=WorkflowDecision
            )
        )

        return response.parsed

    def build_prompt(self, user_query: str) -> str:

        workflow_details = []

        for workflow in self.workflow_registry.get_available_workflows():
            workflow_details.append(f"- {workflow}")

        available_workflows = "\n".join(workflow_details)

        prompt = f"""
        You are an enterprise AI workflow router.

        Your job is to determine which workflow should execute.

        Available workflows:
        {available_workflows}

        Instructions:
        1. Select only ONE workflow.
        2. Return your answer using the provided schema.
        3. Do not explain anything.
        4. Select the workflow that best matches the user's intent.

        User Request: {user_query}
        """

        return prompt
