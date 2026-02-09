"""Smoke test task to validate the benchmark pipeline."""

from __future__ import annotations

import time
from typing import Any, Mapping

from benchmark.tasks.base import Task, TaskResult
from benchmark.tasks.registry import register


@register
class SmokeTask(Task):
    name = "smoke"
    description = "Simple sanity-check task to validate the pipeline."

    def run(self, config: Mapping[str, Any]) -> TaskResult:
        start = time.perf_counter()
        expected = config.get("expected", "ok")
        payload = config.get("payload", "ok")
        success = payload == expected
        score = 1.0 if success else 0.0
        duration = time.perf_counter() - start
        return TaskResult(
            name=self.name,
            success=success,
            score=score,
            duration_s=duration,
            metadata={"expected": expected, "payload": payload},
            output=payload,
        )
