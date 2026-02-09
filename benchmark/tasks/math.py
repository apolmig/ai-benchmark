"""Math reasoning task with deterministic scoring."""

from __future__ import annotations

import time
from typing import Any, Mapping

from benchmark.tasks.base import Task, TaskResult
from benchmark.tasks.registry import register


@register
class MathTask(Task):
    name = "math"
    description = "Evaluate arithmetic reasoning on a fixed expression."

    def run(self, config: Mapping[str, Any]) -> TaskResult:
        start = time.perf_counter()
        expression = config.get("expression", "(12 / 4) + (7 * 3)")
        answer = config.get("answer", 23.0)
        computed = eval(expression, {"__builtins__": {}}, {})
        success = abs(computed - answer) < 1e-6
        score = 1.0 if success else 0.0
        duration = time.perf_counter() - start
        return TaskResult(
            name=self.name,
            success=success,
            score=score,
            duration_s=duration,
            metadata={"expression": expression, "expected": answer, "computed": computed},
            output=str(computed),
        )
