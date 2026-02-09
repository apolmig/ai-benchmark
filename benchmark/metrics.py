"""Metrics aggregation utilities."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from benchmark.tasks.base import TaskResult


@dataclass
class Summary:
    total_tasks: int
    success_rate: float
    avg_score: float
    avg_duration_s: float


def summarize(results: Iterable[TaskResult]) -> Summary:
    results_list = list(results)
    total = len(results_list)
    if total == 0:
        return Summary(total_tasks=0, success_rate=0.0, avg_score=0.0, avg_duration_s=0.0)
    success_rate = sum(result.success for result in results_list) / total
    avg_score = sum(result.score for result in results_list) / total
    avg_duration = sum(result.duration_s for result in results_list) / total
    return Summary(
        total_tasks=total,
        success_rate=success_rate,
        avg_score=avg_score,
        avg_duration_s=avg_duration,
    )
