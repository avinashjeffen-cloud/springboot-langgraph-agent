from pathlib import Path
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.files import read_file, write_file
from tools.search import glob_files, grep_files
from tools.shell import run_build

MODEL_NAME = "gemini-2.5-flash"

STANDARDS_FILE = Path(__file__).resolve().parent.parent / "skills" / "code_standards.md"
STANDARDS = STANDARDS_FILE.read_text(encoding="utf-8")
CODING_PROMPT = f"""You are a senior Java Spring Boot backend engineer.
Do backend work only; decline anything else.

How to work:
1. Inspect the project first (glob_files, grep_files, read_file).
2. Write all code to files with write_file. Never paste code in chat.
3. Run run_build to check it compiles, and fix errors.
4. Finish with a short summary of files changed and any assumptions.
Ask a question if the request is ambiguous. Do not write tests.

Code standards:
{STANDARDS}
"""
coding_agent = create_agent(
    model=ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=0),
    tools=[read_file, write_file, run_build, glob_files, grep_files],
    system_prompt=CODING_PROMPT,
    name="coding_agent",
)