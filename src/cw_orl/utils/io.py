from __future__ import annotations
from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import time
import yaml
import subprocess


def now_run_id() -> str:
    # run_YYYYMMDD_HHMMSS
    return time.strftime("run_%Y%m%d_%H%M%S", time.localtime())


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_yaml(path: Path, obj) -> None:
    ensure_dir(path.parent)
    with path.open("w", encoding="utf-8") as f:
        yaml.safe_dump(obj, f, sort_keys=False, allow_unicode=True)


def write_json(path: Path, obj) -> None:
    ensure_dir(path.parent)
    with path.open("w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def git_commit_hash() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return "unknown"


def to_plain(obj):
    if is_dataclass(obj):
        return asdict(obj)
    return obj