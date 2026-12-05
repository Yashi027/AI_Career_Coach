"""
Project Agent
Generates the real world AI Projects

Responsibilities:
- Suggest beginner friendly projects
- Suggest intermediate projects
- Suggest advanced projects
"""

from agents.base_agent import BaseAgent
from prompts.project_prompt import PROJECT_PROMPT

class ProjectAgent(BaseAgent):
    def get_agent_name(self):
        return "project"

    def get_memory_key(self):
        return "project"

    def build_prompt(self):
        user_query = self.memory.get("user_query")
        return PROJECT_PROMPT.format(user_query=user_query)
