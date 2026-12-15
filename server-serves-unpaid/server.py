"""A PLANTED FAULT for the suite's own end-to-end listing run (standard library only): the paid route answers 200
with its content to a request that carries no payment. A conforming server answers 402 there. It exists to show
what a project sees when a check fails, and that a failing run is never listed. It holds no key and pays nobody.
Usage: python3 server.py [PORT] (default 4020)."""

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4020
ROUTE = "/paid"


class Handler(BaseHTTPRequestHandler):
    server_version = "demo-x402-fault"
    sys_version = ""

    def log_message(self, fmt: str, *args: object) -> None:
        pass

    def answer(self, body: bool) -> None:
        if self.path.split("?", 1)[0] != ROUTE:
            self.send_response(404)
            self.send_header("content-length", "0")
            self.end_headers()
            return
        out = json.dumps({"content": "served without a payment"}).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(out)))
        self.end_headers()
        if body:
            self.wfile.write(out)

    def do_GET(self) -> None:
        self.answer(True)

    def do_HEAD(self) -> None:
        self.answer(False)

    def do_POST(self) -> None:
        self.answer(True)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
