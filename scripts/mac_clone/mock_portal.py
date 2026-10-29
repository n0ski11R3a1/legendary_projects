#!/usr/bin/env python3
"""Local-only portal mock for testing HTTP response handling.

Run with: python3 scripts/mac_clone/mock_portal.py
Test with: curl http://127.0.0.1:8765/status
           curl http://127.0.0.1:8765/logout
"""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


class PortalHandler(BaseHTTPRequestHandler):
    server_version = "LocalPortalMock/1.0"
    sys_version = ""

    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/status":
            self._send_response(
                200,
                b"<!doctype html><html><body><h1>Hi, TestUser!</h1></body></html>\n",
                "text/html; charset=utf-8",
            )
        elif path == "/logout":
            self._send_response(200, b"Logged out\n", "text/plain; charset=utf-8")
        else:
            self._send_response(404, b"Not found\n", "text/plain; charset=utf-8")

    def do_HEAD(self):
        self._method_not_allowed()

    def do_POST(self):
        self._method_not_allowed()

    def do_PUT(self):
        self._method_not_allowed()

    def do_PATCH(self):
        self._method_not_allowed()

    def do_DELETE(self):
        self._method_not_allowed()

    def do_OPTIONS(self):
        self._method_not_allowed()

    def _method_not_allowed(self):
        self.send_response(405)
        self.send_header("Allow", "GET")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _send_response(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description="Run a localhost-only portal mock.")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()

    server = ThreadingHTTPServer(("127.0.0.1", args.port), PortalHandler)
    print(f"Portal mock listening on http://127.0.0.1:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping portal mock.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()