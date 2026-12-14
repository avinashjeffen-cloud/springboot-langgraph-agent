"""tools/search.py - find files by name and find text inside Java files."""
from langchain_core.tools import tool
from tools.common import PROJECT_ROOT, safe_path

@tool
def glob_files(pattern: str) -> str:
    """Find files by glob pattern, relative to the project root.

    Examples: "**/*.java", "pom.xml".

    Args:
        pattern: A relative glob pattern.
    """
    if pattern.startswith("/") or ".." in pattern:
        return "ERROR: pattern must be relative and must not contain '..'"
    matches = [
        p.relative_to(PROJECT_ROOT).as_posix()
        for p in PROJECT_ROOT.glob(pattern)
        if p.is_file()
    ]
    return "\n".join(sorted(matches)) or "No files matched."


@tool
def grep_files(text: str, path: str = ".") -> str:
    """Search for text inside .java files. Returns 'file:line: text' for each match.

    Args:
        text: The text to look for, e.g. "@RestController".
        path: Folder to search, relative to the project root.
    """
    try:
        base = safe_path(path)
    except ValueError as e:
        return f"ERROR: {e}"
    results = []
    for file in base.rglob("*.java"):
        for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), start=1):
            if text in line:
                results.append(f"{file.relative_to(PROJECT_ROOT).as_posix()}:{number}: {line.strip()}")
    return "\n".join(results) or "No matches."