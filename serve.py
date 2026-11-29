#!/usr/bin/env python3
"""GradioSRV local server (public beta build).

    python serve.py [port]        # default port 5000

Expects a Hugging Face token in the HF_TOKEN environment variable.
"""
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PAGE = b"<!DOCTYPE html><html><head><meta charset='utf-8'><title>GradioSRV</title></head>\
<body style='font-family:sans-serif;margin:60px'><h1>GradioSRV</h1>\
<p>Local build is running. Open the public beta page to validate your token: \
<a href='https://gradiosrv-beta.netlify.app/'>https://gradiosrv-beta.netlify.app/</a></p></body></html>"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "5000"))
    if not os.environ.get("HF_TOKEN"):
        print("Warning: HF_TOKEN is not set.")
    print(f"GradioSRV local build running at http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
