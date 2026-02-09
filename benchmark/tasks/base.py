"""Base task definitions for the benchmark."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping


@dataclass
class TaskResult:
    name: str
    success: bool
    score: float
    duration_s: float
    metadata: Mapping[str, Any] = field(default_factory=dict)
    output: str | None = None


class Task:
    """Base class for benchmark tasks."""

    name: str = "base"
    description: str = ""

    def run(self, config: Mapping[str, Any]) -> TaskResult:
        raise NotImplementedError("Task subclasses must implement run().")
