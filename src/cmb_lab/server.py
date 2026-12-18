"""Local HTTP server: page + JSON API on 127.0.0.1:14780."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import PAGE

PORT = 14780

def make_handler():
    class H(BaseHTTPRequestHandler):
        def _send(self, code, body, ctype="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            if self.path == "/":
                self._send(200, PAGE, "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._send(200, json.dumps({"ok": True, "agente": "ara1478", "porta": PORT}))
            elif self.path == "/api/demo":
                self._send(200, json.dumps(demo()))
            else:
                self._send(404, json.dumps({"error": "not found"}))
        def do_POST(self):
            if self.path != "/api/analyze":
                return self._send(404, json.dumps({"error": "not found"}))
            try:
                length = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(length) or b"{}")
                self._send(200, json.dumps(analyze(payload)))
            except Exception as exc:
                self._send(400, json.dumps({"error": str(exc)}))
        def log_message(self, *args):
            pass
    return H

def serve(port=PORT):
    srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler())
    print(f"ARA 1478 at http://127.0.0.1:{port}")
    srv.serve_forever()
