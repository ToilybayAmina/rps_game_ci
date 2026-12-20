import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import urlopen

from training_site import Handler


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join(timeout=2)

    def test_pages_and_escaping(self):
        base = f"http://127.0.0.1:{self.server.server_port}"
        for page in ("/", "/about", "/search?q=book"):
            with self.subTest(page=page), urlopen(base + page) as response:
                self.assertEqual(response.status, 200)
                self.assertEqual(response.headers["X-Frame-Options"], "DENY")
                self.assertIn("default-src 'none'", response.headers["Content-Security-Policy"])
                self.assertIsNone(response.headers.get("Server"))
        with urlopen(base + "/search?q=%3Cscript%3E") as response:
            self.assertIn(b"&lt;script&gt;", response.read())


if __name__ == "__main__":
    unittest.main()

