# Manual Handoff

Use this handoff in the manual implementation flow when you want an external implementer to complete the requirement without spending LLM API calls.

## Instruction for Implementer

Read the requirement and constraints below, inspect the target project, implement the change directly in the workspace, and run the configured local checks. Do not call the AI Factory LLM pipeline for this task.

## Target Project

- Root: /Users/batur/Documents/Projects/bytecraft/agentic/myproject
- Allowed paths: src, tests
- Typecheck: pnpm typecheck
- Lint: (not configured)
- Test: pnpm test

## Existing Files

- .gitignore
- constraints/.gitkeep
- constraints/RQ-0001-python-http-hello-world.json
- factory.config.json
- package.json
- pyproject.toml
- requirements/.gitkeep
- requirements/RQ-0001-python-http-hello-world.md
- src/__init__.py
- src/main.py
- templates/.gitkeep
- tests/test_main.py

## Requirement

# Python HTTP Hello World Server

Build a minimal Python HTTP server. When the server is started and a browser opens the root URL, the page must display Hello World.

## Acceptance Criteria

- Use Python standard library only.
- Do not use Flask, FastAPI, Django, or any external web framework.
- Implement the server in src/main.py.
- Starting the app must run an HTTP server on localhost.
- The server must listen on port 8000 by default.
- A GET request to / must return HTTP 200.
- The response body for / must contain exactly Hello World.
- The response content type must be text/plain or text/html.
- Keep the code simple enough for a learning project.
- The generated Python code must pass the configured typecheck command.
- The generated tests must pass the configured test command.

## Notes

Use http.server or an equivalent Python standard library module. The server may expose a main() function for tests and start the blocking server only inside the if __name__ == "__main__" block.


## Constraints

```json
{
  "targetFiles": [
    "src/main.py",
    "tests/test_main.py"
  ],
  "stack": "Python standard library HTTP server",
  "forbidden": [
    "Flask",
    "FastAPI",
    "Django",
    "External HTTP framework",
    "Node.js",
    "TypeScript"
  ],
  "server": {
    "host": "localhost",
    "port": 8000,
    "rootPath": "/",
    "expectedBody": "Hello World"
  },
  "notes": [
    "Use only Python standard library modules.",
    "Avoid starting a blocking server during test import.",
    "Tests should validate the request handler behavior without requiring a long-running manual server process."
  ]
}
```
