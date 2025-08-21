class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, description: str):
        self.tasks.append(description)

    def list_tasks(self):
        return self.tasks
