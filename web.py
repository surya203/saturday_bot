import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

import ollama

MODEL = "llama3.2:3b"
ROOT = Path(__file__).parent
os.chdir(ROOT)


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/chat":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        messages = body.get("messages", [])

        try:
            reply = ollama.chat(model=MODEL, messages=messages)
            payload = {"reply": reply["message"]["content"]}
            status = 200
        except Exception as exc:
            payload = {"error": str(exc)}
            status = 500

        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("Saturday Bot is running at http://127.0.0.1:8000")
    server.serve_forever()
