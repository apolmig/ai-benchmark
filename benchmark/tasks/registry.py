"""Task registration and lookup."""

from __future__ import annotations

from typing import Iterable, TypeVar

from benchmark.tasks.base import Task

_TASKS: dict[str, Task] = {}


TaskType = TypeVar("TaskType", bound=Task)


def register(task: Task | type[TaskType]) -> Task:
    instance = task() if isinstance(task, type) else task
    if instance.name in _TASKS:
        raise ValueError(f"Task '{instance.name}' already registered.")
    _TASKS[instance.name] = instance
    return instance


def get(task_name: str) -> Task:
    if task_name not in _TASKS:
        available = ", ".join(sorted(_TASKS))
        raise KeyError(f"Unknown task '{task_name}'. Available: {available}")
    return _TASKS[task_name]


def all_tasks() -> Iterable[Task]:
    return _TASKS.values()
