"""tools/files.py - read and write project files."""
from langchain_core.tools import tool
from tools.common import safe_path
@tool
def read_file(path: str) -> str:
    """Read a text file inside the project and return its contents.

    Args:
        path: File path relative to the project root.
    """
    try:
        return safe_path(path).read_text(encoding="utf-8")
    except (ValueError, OSError) as e:
        return f"ERROR: {e}"

@tool
def write_file(path: str, content: str, overwrite: bool = False) -> str:
    """Write a text file inside the project. Missing folders are created.

    Refuses to replace an existing file unless overwrite is true. Only set overwrite
    to true when the user asked you to change that existing file.

    Args:
        path: File path relative to the project root.
        content: The complete file contents.
        overwrite: Set true to replace an existing file.
    """
    try:
        file = safe_path(path)
        if file.exists() and not overwrite:
            return f"ERROR: {path} already exists. Use overwrite=true only if the user asked for a change."
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
    except (ValueError, OSError) as e:
        return f"ERROR: {e}"
    return f"Wrote {len(content)} characters to {path}"