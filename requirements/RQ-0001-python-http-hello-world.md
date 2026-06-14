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
