"""Synthetic local-only web app for a passive ZAP baseline scan."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from html import escape
from urllib.parse import parse_qs, urlsplit


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            body = '<h1>Training shop</h1><a href="/about">About</a><a href="/search?q=book">Search</a>'
            status = 200
        elif url.path == "/about":
            body = "<h1>About the training shop</h1><a href='/'>Home</a>"
            status = 200
        elif url.path == "/search":
            query = parse_qs(url.query).get("q", [""])[0][:100]
            body = f"<h1>Search</h1><p>{escape(query)}</p><a href='/'>Home</a>"
            status = 200
        else:
            body = "<h1>Not found</h1>"
            status = 404
        payload = ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
                   "<title>Training shop</title></head><body>" + body + "</body></html>").encode()
        # Do not disclose the Python HTTP server version in the Server header.
        self.send_response_only(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header("Cache-Control", "private, max-age=0, must-revalidate")
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()

