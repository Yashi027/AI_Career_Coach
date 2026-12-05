"""
Agent Orchestrator for managing and coordinating different AI agents.

Responsibilities:
- Register and manage AI agents
- Execute selected workflow
- Retry failed agents
- Track execution status and errors
- Return the final response
"""

from typing import List
from agents.base_agent import BaseAgent
from memory.shared_memory import SharedMemory
from models.agent_response import AgentResponse
from typing import Dict
from models.agent_execution_results import AgentExecutionResult
from concurrent.futures import ThreadPoolExecutor
import time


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
        self._execution_results: List[AgentExecutionResult] = []
        self._approval_required_agents = {
            "reviewer"
        }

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

        self._execution_results.clear()

        final_response = None
        for step, agent_name in enumerate(workflow, start=1):
            if isinstance(agent_name, list):
                parallel_response = self._execute_parallel(agent_name)
                if parallel_response:
                    final_response = parallel_response[-1]
            else:
                agent = self._agents.get(agent_name.lower())
                if agent is None:
                    raise ValueError(f"Agent {agent_name} is not registered.")
                print(f"\n Step {step}: Executing agent {agent_name}...")

                if agent_name.lower() in self._approval_required_agents:
                    approved = self._request_human_approval(agent)
                    if not approved:
                        print(f"{agent.get_agent_name()} agent execution cancelled")
                        self._execution_results.append(
                        AgentExecutionResult(
                            agent_name = agent.get_agent_name(),
                            status = "SKIPPED",
                            attempts = 0,
                            execution_time = 0,
                            error_message = "Execution rejected by the user"
                        )
                    )

                    print("\nWorkflow stopped by the user...")
                        
                final_response = self.execute_with_retry(agent)
                print(f"{agent.get_agent_name()} completed successfully")

        print("Workflow completed...")
        return final_response

    def execute_with_retry(self, agent: BaseAgent) -> AgentResponse:
        """
        Execute the selected workflow with retry mechanism.
        """
        start_time = time.time()
        for attempt in range(1, self.MAX_RETRIES+1):
            try:
                print(f"Attempt: {attempt}")
                response = agent.execute()
                execution_time = time.perf_counter() - start_time
                self._execution_results.append(
                    AgentExecutionResult(
                        agent_name = agent.get_agent_name(),
                        status = "Success",
                        attempts = attempt,
                        execution_time = execution_time
                    )
                )
                print(f"\nSuccess")
                return response
            except Exception as e:
                lastException = e
                print(f"Attempt {attempt} failed... {e}")
                if attempt < self.MAX_RETRIES:
                    print("Retrying...")

        execution_time = time.perf_counter() - start_time   
        self._execution_results.append(
            AgentExecutionResult(
                agent_name = agent.get_agent_name(),
                status = "Failed",
                attempts = self.MAX_RETRIES,
                execution_time = execution_time,
                error_message = str(lastException)
            )
        )   

        raise RuntimeError(
            f"{agent.get_agent_name()}"
            f"after {self.MAX_RETRIES} attempts"
        )   from lastException

    def _request_human_approval(self, agent: BaseAgent) -> bool:
        """
        Ask the user for for a approval before execution of a critial AI agent
        Returns 
            true if approved
            false otherwise
        """
        print("========= Human Approval =========")
        print(f"{agent.get_agent_name()} Agent requires manual approval")
        while True:
            choice = input("Approve Execution ? (Y/N) : ").strip().lower()
            if choice == "y":
                return True
            if choice == "n":
                return False
            print("Invalid input. Please enter Y or N")

    def _execute_parallel(self, agent_names: List[str]) :
        print("Executing Parallel Agents...")

        with ThreadPoolExecutor(
            max_workers=len(agent_names)
        ) as ex:
            futures = []
            for agent_name in agent_names:
                agent = self._agents[agent_name.lower()]
                futures.append(
                    ex.submit(self.execute_with_retry, agent)
                )

            responses = []
            for future in futures:
                responses.append(future.result())
        return responses

    def get_execution_results(self) -> List[AgentExecutionResult]:
        """
        Return execution result
        """
        return self._execution_results

    def display_execution_summary(self) -> None:
        """
        Display execution summary
        """
        print("=========Agent Execution Summary=========")
        for result in self._execution_results:
            result.display()