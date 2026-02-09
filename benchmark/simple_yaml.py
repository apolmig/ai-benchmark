"""Minimal YAML parser for limited benchmark configs."""

from __future__ import annotations

from typing import Any


def parse_simple_yaml(text: str) -> dict[str, Any]:
    lines = [line.rstrip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    root: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(0, root)]
    index = 0

    while index < len(lines):
        line = lines[index]
        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()

        while stack and indent < stack[-1][0]:
            stack.pop()

        current_container = stack[-1][1]

        if content.startswith("- "):
            if not isinstance(current_container, list):
                raise ValueError("Invalid YAML structure: list item without list context.")
            value = _parse_scalar(content[2:].strip())
            current_container.append(value)
            index += 1
            continue

        key, sep, value_str = content.partition(":")
        if not sep:
            raise ValueError(f"Invalid YAML line: {content}")
        key = key.strip()
        value_str = value_str.strip()

        if value_str == "":
            next_container: Any = {}
            next_line = _peek_next(lines, index + 1)
            if next_line is not None:
                next_indent = len(next_line) - len(next_line.lstrip(" "))
                if next_indent > indent and next_line.strip().startswith("- "):
                    next_container = []
            if not isinstance(current_container, dict):
                raise ValueError("Invalid YAML structure: mapping entry inside list.")
            current_container[key] = next_container
            stack.append((indent + 1, next_container))
        else:
            if not isinstance(current_container, dict):
                raise ValueError("Invalid YAML structure: mapping entry inside list.")
            current_container[key] = _parse_scalar(value_str)
        index += 1

    return root


def _peek_next(lines: list[str], start: int) -> str | None:
    for offset in range(start, len(lines)):
        if lines[offset].strip():
            return lines[offset]
    return None


def _parse_scalar(value: str) -> Any:
    if value.startswith(('"', "'")) and value.endswith(('"', "'")):
        return value[1:-1]
    lower = value.lower()
    if lower in {"true", "false"}:
        return lower == "true"
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        return value
