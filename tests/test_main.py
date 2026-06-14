import threading
import unittest
from urllib.request import urlopen

from src.main import HelloWorldHandler, create_server


class HelloWorldServerTest(unittest.TestCase):
    def test_root_returns_hello_world(self):
        server = create_server("localhost", 0, HelloWorldHandler)
        thread = threading.Thread(target=server.serve_forever)
        thread.daemon = True
        thread.start()

        try:
            host, port = server.server_address
            with urlopen(f"http://{host}:{port}/", timeout=2) as response:
                body = response.read().decode("utf-8")
                content_type = response.headers.get("Content-Type", "")

            self.assertEqual(response.status, 200)
            self.assertEqual(body, "Hello World")
            self.assertTrue(
                content_type.startswith("text/plain") or content_type.startswith("text/html")
            )
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
