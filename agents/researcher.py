
class ResearchAgent:
    def __init__(self, name):
        self.name = name

    def run(self, task, context):
        return f"{task} -> 基于经验生成建议"
