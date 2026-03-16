import pytest
from task_flow.manager import TaskManager


@pytest.fixture
def manager():
    return TaskManager()


# --- add_task ---

def test_add_task_simple(manager):
    task = manager.add_task("Buy groceries")
    assert task["title"] == "Buy groceries"
    assert task["description"] == ""
    assert task["completed"] is False
    assert "id" in task
    assert "created_at" in task


def test_add_task_with_description(manager):
    task = manager.add_task("Write report", description="Q1 financial report")
    assert task["title"] == "Write report"
    assert task["description"] == "Q1 financial report"


def test_add_multiple_tasks_unique_ids(manager):
    t1 = manager.add_task("Task A")
    t2 = manager.add_task("Task B")
    t3 = manager.add_task("Task C")
    ids = {t1["id"], t2["id"], t3["id"]}
    assert len(ids) == 3


# --- get_task ---

def test_get_existing_task(manager):
    task = manager.add_task("Existing task")
    fetched = manager.get_task(task["id"])
    assert fetched is not None
    assert fetched["id"] == task["id"]


def test_get_nonexistent_task(manager):
    result = manager.get_task(999)
    assert result is None


# --- list_tasks ---

def test_list_tasks_empty(manager):
    assert manager.list_tasks() == []


def test_list_tasks_with_items(manager):
    manager.add_task("Task 1")
    manager.add_task("Task 2")
    tasks = manager.list_tasks()
    assert len(tasks) == 2


def test_list_tasks_only_pending(manager):
    t1 = manager.add_task("Pending task")
    t2 = manager.add_task("Done task")
    manager.complete_task(t2["id"])
    pending = manager.list_tasks(only_pending=True)
    assert len(pending) == 1
    assert pending[0]["id"] == t1["id"]


# --- complete_task ---

def test_complete_existing_task(manager):
    task = manager.add_task("Finish homework")
    result = manager.complete_task(task["id"])
    assert result is True
    assert manager.get_task(task["id"])["completed"] is True


def test_complete_nonexistent_task(manager):
    result = manager.complete_task(999)
    assert result is False


# --- remove_task ---

def test_remove_existing_task(manager):
    task = manager.add_task("To be removed")
    result = manager.remove_task(task["id"])
    assert result is True
    assert manager.get_task(task["id"]) is None


def test_remove_nonexistent_task(manager):
    result = manager.remove_task(999)
    assert result is False


# --- get_stats ---

def test_get_stats_mixed(manager):
    manager.add_task("Task 1")
    t2 = manager.add_task("Task 2")
    manager.add_task("Task 3")
    manager.complete_task(t2["id"])
    stats = manager.get_stats()
    assert stats["total"] == 3
    assert stats["completed"] == 1
    assert stats["pending"] == 2


def test_get_stats_empty(manager):
    stats = manager.get_stats()
    assert stats == {"total": 0, "completed": 0, "pending": 0}


# --- state persistence ---

def test_state_persists_across_operations(manager):
    t1 = manager.add_task("Persistent task")
    manager.complete_task(t1["id"])
    manager.add_task("Another task")
    tasks = manager.list_tasks()
    assert len(tasks) == 2
    assert manager.get_task(t1["id"])["completed"] is True
