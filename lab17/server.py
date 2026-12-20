"""Local study API for JMeter lab: catalog search with deterministic data."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit
import json

ITEMS = [
    {"id": i, "name": f"{kind} {i}", "price": 1000 + i * 17}
    for i in range(1, 601)
    for kind in ["phone", "laptop", "book", "camera", "tablet"]
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/health":
            payload = {"status": "ok"}
        elif url.path == "/search":
            q = parse_qs(url.query).get("q", [""])[0].strip().lower()
            if not q:
                self.send_error(400, "q is required")
                return
            found = [item for item in ITEMS if q in item["name"]]
            payload = {"query": q, "count": len(found), "items": found[:20]}
        else:
            self.send_error(404)
            return
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    print("Study API: http://127.0.0.1:8765/search?q=phone", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
