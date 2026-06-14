from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Type

HOST = "localhost"
PORT = 8000
RESPONSE_BODY = b"Hello World"


class HelloWorldHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/":
            self.send_response(404)
            self.end_headers()
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(RESPONSE_BODY)))
        self.end_headers()
        self.wfile.write(RESPONSE_BODY)

    def log_message(self, format: str, *args: object) -> None:
        return


def create_server(
    host: str = HOST,
    port: int = PORT,
    handler_class: Type[BaseHTTPRequestHandler] = HelloWorldHandler,
) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), handler_class)


def main() -> None:
    server = create_server()
    print(f"Serving Hello World on http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
