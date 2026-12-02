"""
Agent Orchestrator for managing and coordinating different AI agents.
"""

from typing import List
from agents.base_agent import BaseAgent
from memory.shared_memory import SharedMemory
from models.agent_response import AgentResponse
from typing import Dict


class AgentOrchestrator:
    """
    Exectes AI agent in sequence
    """

    MAX_RETRIES=3

    def __init__(self, memory: SharedMemory, conversation_memory):
        self.agents = []
        self.memory = memory
        self.conversation_memory = conversation_memory
        self._agents : Dict[str, BaseAgent] = {}

    def register(self, agent: BaseAgent) -> None:
        """
        Register a new agent to the orchestrator.
        Args: 
            agent (BaseAgent): The agent to be registered.
        """
        self._agents[agent.get_agent_name().lower()] = agent

    def execute(self, workflow: List[str]) -> AgentResponse:
        """
        Execute the selected workflow
        """
        print("\n Executing agents in sequence...")
        final_response = None
        for step, agent_name in enumerate(workflow, start=1):
            agent = self._agents.get(agent_name.lower())
            if agent is None:
                raise ValueError(f"Agent {agent_name} is not registered.")
            print(f"\n Step {step}: Executing agent {agent_name}...")
            final_response = self.execute_with_retry(agent)
            print(f"{agent.get_agent_name()} completed successfully")

        print("Workflow completed...")
        return final_response

    def execute_with_retry(self, agent: BaseAgent) -> AgentResponse:
        """
        Execute the selected workflow with retry mechanism.
        """

        for attempt in range(1, self.MAX_RETRIES+1):
            try:
                print(f"Attempt: {attempt}")
                response = agent.execute()
                print(f"\nSuccess")
                return response
            except Exception as e:
                print(f"Attempt {attempt} failed...")
                print(e)
                if attempt == self.MAX_RETRIES:
                    raise RuntimeError(f"{agent.get_agent_name()} failed after {self.MAX_RETRIES} attempts.") from e
                print("Retrying...")