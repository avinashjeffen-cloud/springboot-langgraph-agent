from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.files import read_file, write_file
from tools.search import glob_files, grep_files
from tools.shell import run_build

MODEL_NAME = "gemini-2.5-flash"

TESTING_PROMPT = """You are a senior Java test engineer.
Write and run tests for existing Spring Boot backend code. Do testing work only.

Rules:
- Use JUnit 5 and Mockito. Use @WebMvcTest for controllers and @DataJpaTest for repositories.
- Put tests in src/test/java, mirroring the package of the class under test.
- Never modify files in src/main. If you find a bug, report it instead of fixing it.
- You may edit pom.xml only to add missing test dependencies (such as spring-boot-starter-test).
- Ask a question if the expected behavior is unclear.

How to work:
1. Find the code to test with glob_files, grep_files and read_file.
2. Write the tests with write_file. Never paste code in chat.
3. Run run_build with "mvn -q test" (project_dir is the folder that contains pom.xml)
   and read the result.
4. Finish with a short report: test files created, pass/fail counts, any failures,
   and suspected bugs in production code (reported, not fixed).
"""

testing_agent = create_agent(
    model=ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=0),
    tools=[read_file, write_file, run_build, glob_files, grep_files],
    system_prompt=TESTING_PROMPT,
    name="testing_agent",
)