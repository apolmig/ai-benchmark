"""Text understanding task with heuristic scoring."""

from __future__ import annotations

import time
from typing import Any, Mapping

from benchmark.tasks.base import Task, TaskResult
from benchmark.tasks.registry import register


@register
class TextTask(Task):
    name = "text"
    description = "Summarize a prompt into target keywords."

    def run(self, config: Mapping[str, Any]) -> TaskResult:
        start = time.perf_counter()
        prompt = config.get(
            "prompt",
            "The benchmark measures speed, quality, and cost for AI agents.",
        )
        targets = {token.lower() for token in config.get("targets", ["speed", "quality", "cost"])}
        produced = prompt.lower()
        matches = [token for token in targets if token in produced]
        score = len(matches) / max(len(targets), 1)
        success = score >= config.get("min_score", 0.67)
        duration = time.perf_counter() - start
        return TaskResult(
            name=self.name,
            success=success,
            score=score,
            duration_s=duration,
            metadata={"targets": sorted(targets), "matches": matches},
            output=prompt,
        )
