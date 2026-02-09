"""Task package that auto-registers built-in tasks."""

from benchmark.tasks.math import MathTask  # noqa: F401
from benchmark.tasks.smoke import SmokeTask  # noqa: F401
from benchmark.tasks.text import TextTask  # noqa: F401

__all__ = ["MathTask", "SmokeTask", "TextTask"]
