"""tools/common.py - the project root and the path check shared by all tools."""
import os
from pathlib import Path
PROJECT_ROOT = Path(os.environ.get("PROJECT_ROOT", Path.cwd())).resolve()

def safe_path(path: str) -> Path:
    """Resolve `path` inside the project root. Raise ValueError if it escapes."""
    resolved = (PROJECT_ROOT / path).resolve()
    if resolved != PROJECT_ROOT and PROJECT_ROOT not in resolved.parents:
        raise ValueError(f"Path is outside the project: {path}")
    return resolved