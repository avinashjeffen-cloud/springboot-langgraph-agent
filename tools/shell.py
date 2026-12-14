"""tools/shell.py - run Maven or Gradle builds, and nothing else."""
import subprocess
from langchain_core.tools import tool
from tools.common import safe_path

ALLOWED_PROGRAMS = ("mvn", "./mvnw", "gradle", "./gradlew")

@tool
def run_build(command: str, project_dir: str = ".") -> str:
    """Run a Maven or Gradle build command and return SUCCESS or FAILED plus the output.

    Only mvn, ./mvnw, gradle and ./gradlew are allowed. Example: "mvn -q compile".

    Args:
        command: The build command.
        project_dir: Folder containing pom.xml or build.gradle, relative to the project root.
    """
    parts = command.split()
    if not parts or parts[0] not in ALLOWED_PROGRAMS:
        return f"ERROR: only these programs are allowed: {ALLOWED_PROGRAMS}"
    try:
        result = subprocess.run(
            parts, cwd=safe_path(project_dir), capture_output=True, text=True, timeout=300
        )
    except (ValueError, OSError, subprocess.TimeoutExpired) as e:
        return f"ERROR: {e}"
    status = "SUCCESS" if result.returncode == 0 else "FAILED"
    return f"{status}\n{result.stdout}{result.stderr}"