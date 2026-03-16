from datetime import datetime, timezone


class TaskManager:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, title, description=""):
        task_id = self._next_id
        self._tasks[task_id] = {
            "id": task_id,
            "title": title,
            "description": description,
            "completed": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self._next_id += 1
        return self._tasks[task_id]

    def get_task(self, task_id):
        return self._tasks.get(task_id)

    def list_tasks(self, only_pending=False):
        tasks = list(self._tasks.values())
        if only_pending:
            tasks = [t for t in tasks if not t["completed"]]
        return tasks

    def complete_task(self, task_id):
        task = self._tasks.get(task_id)
        if task is None:
            return False
        task["completed"] = True
        return True

    def remove_task(self, task_id):
        if task_id not in self._tasks:
            return False
        del self._tasks[task_id]
        return True

    def get_stats(self):
        tasks = list(self._tasks.values())
        total = len(tasks)
        completed = sum(1 for t in tasks if t["completed"])
        return {
            "total": total,
            "completed": completed,
            "pending": total - completed,
        }
