
import time

class ExecutorAgent:
    def __init__(self, name):
        self.name = name

    def run(self, task, context):
        time.sleep(0.5)
        return f"{task} 执行完成"
