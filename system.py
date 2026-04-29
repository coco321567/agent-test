
from agents.planner import PlannerAgent
from agents.researcher import ResearchAgent
from agents.executor import ExecutorAgent

class MultiAgentSystem:
    def __init__(self):
        self.planner = PlannerAgent("Planner")
        self.researcher = ResearchAgent("Researcher")
        self.executor = ExecutorAgent("Executor")

    def run(self, task: str):
        subtasks = self.planner.run(task, {})
        results = []

        for subtask in subtasks:
            info = self.researcher.run(subtask, {})
            result = self.executor.run(subtask, {"info": info})
            results.append({"task": subtask, "info": info, "result": result})

        return results
