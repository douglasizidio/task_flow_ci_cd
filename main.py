from task_flow.manager import TaskManager


def main():
    tm = TaskManager()

    print("=== Task Flow Demo ===\n")

    t1 = tm.add_task("Learn GitHub Actions", description="Configure CI pipeline")
    t2 = tm.add_task("Write unit tests", description="Use pytest")
    t3 = tm.add_task("Push to GitHub")

    print("Tasks added:")
    for task in tm.list_tasks():
        status = "done" if task["completed"] else "pending"
        print(f"  [{task['id']}] {task['title']} — {status}")

    tm.complete_task(t1["id"])
    tm.complete_task(t2["id"])

    print("\nAfter completing first two tasks:")
    stats = tm.get_stats()
    print(f"  Total: {stats['total']} | Completed: {stats['completed']} | Pending: {stats['pending']}")

    print("\nPending tasks only:")
    for task in tm.list_tasks(only_pending=True):
        print(f"  [{task['id']}] {task['title']}")


if __name__ == "__main__":
    main()
