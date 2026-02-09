"""Configuration loading with minimal YAML support."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any, Mapping

from benchmark.simple_yaml import parse_simple_yaml


def load_config(path: Path) -> Mapping[str, Any]:
    text = path.read_text(encoding="utf-8")
    if importlib.util.find_spec("yaml") is None:
        return parse_simple_yaml(text)
    import yaml

    return yaml.safe_load(text) or {}
