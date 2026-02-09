"""CLI entrypoint for running benchmarks."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Mapping

from benchmark.config import load_config
from benchmark.metrics import summarize
from benchmark.tasks import registry
from benchmark.tasks.base import TaskResult
from benchmark.tasks import MathTask, SmokeTask, TextTask  # noqa: F401


def select_tasks(config: Mapping[str, Any], cli_tasks: list[str] | None) -> list[str]:
    configured = config.get("tasks", [task.name for task in registry.all_tasks()])
    selected = cli_tasks if cli_tasks else configured
    return list(dict.fromkeys(selected))


def run_task(task_name: str, config: Mapping[str, Any]) -> TaskResult:
    task = registry.get(task_name)
    task_config = config.get("task_configs", {}).get(task_name, {})
    return task.run(task_config)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the AI benchmark suite.")
    parser.add_argument("--config", type=Path, required=True, help="Path to config YAML.")
    parser.add_argument("--tasks", nargs="*", help="Optional list of task names.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON output.")
    args = parser.parse_args()

    config = load_config(args.config)
    selected = select_tasks(config, args.tasks)

    results: list[TaskResult] = []
    for task_name in selected:
        results.append(run_task(task_name, config))

    summary = summarize(results)
    cost_per_second = config.get("runtime", {}).get("cost_per_second", 0.0)
    total_cost = sum(result.duration_s * cost_per_second for result in results)

    if args.json:
        payload = {
            "summary": {
                "total_tasks": summary.total_tasks,
                "success_rate": summary.success_rate,
                "avg_score": summary.avg_score,
                "avg_duration_s": summary.avg_duration_s,
                "estimated_cost": total_cost,
            },
            "results": [result.__dict__ for result in results],
        }
        print(json.dumps(payload, indent=2))
    else:
        print("Benchmark summary")
        print("=================")
        print(f"Tasks run: {summary.total_tasks}")
        print(f"Success rate: {summary.success_rate:.2%}")
        print(f"Average score: {summary.avg_score:.2f}")
        print(f"Average duration: {summary.avg_duration_s:.3f}s")
        print(f"Estimated cost: ${total_cost:.4f}")
        print("\nTask results")
        print("------------")
        for result in results:
            print(
                f"{result.name:<10} success={result.success} "
                f"score={result.score:.2f} duration={result.duration_s:.3f}s"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
