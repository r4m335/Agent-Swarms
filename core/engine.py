import os
from typing import Dict, Any, List, Optional, Callable
from abc import ABC, abstractmethod

class AgentResponse:
    def __init__(self, data: Dict[str, Any], status: str = "success", error: Optional[str] = None):
        self.data = data
        self.status = status
        self.error = error

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def execute(self, state: Dict[str, Any]) -> AgentResponse:
        raise NotImplementedError("Subclasses must implement execute()")

class WorkflowState:
    def __init__(self):
        self.data: Dict[str, Any] = {}
        self.history: List[Dict[str, Any]] = []

    def update(self, key: str, value: Any):
        self.data[key] = value

class Orchestrator:
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.graph: Dict[str, List[str]] = {}
        self.state = WorkflowState()

    def register_agent(self, agent: BaseAgent):
        self.agents[agent.name] = agent

    def add_edge(self, from_agent: str, to_agent: str):
        if from_agent not in self.graph:
            self.graph[from_agent] = []
        self.graph[from_agent].append(to_agent)

    async def run(self, initial_state: Dict[str, Any], start_agent: str):
        self.state.data = initial_state
        current_agent_name = start_agent
        
        while current_agent_name:
            agent = self.agents.get(current_agent_name)
            if not agent:
                print(f"Agent {current_agent_name} not found.")
                break
                
            print(f"Executing Agent: {current_agent_name}")
            response = await agent.execute(self.state.data)
            
            if response.status == "success":
                self.state.data.update(response.data)
                self.state.history.append({"agent": current_agent_name, "status": "success"})
                
                # Simple sequential flow for MVP: follow the first edge
                next_agents = self.graph.get(current_agent_name, [])
                current_agent_name = next_agents[0] if next_agents else None
            else:
                print(f"Agent {current_agent_name} failed: {response.error}")
                self.state.history.append({"agent": current_agent_name, "status": "failed", "error": response.error})
                break
        
        return self.state.data

if __name__ == "__main__":
    print("Orchestration layer initialized.")
