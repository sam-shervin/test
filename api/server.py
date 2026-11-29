"""Count visits in Redis, to show that services can talk and data survives a redeploy."""

import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def count_visit():
    with socket.create_connection(("cache", 6379), timeout=3) as connection:
        connection.sendall(b"INCR visits\r\n")
        return int(connection.recv(64).strip().lstrip(b":"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"shared workflow v3, visits: {count_visit() if self.path == '/' else 0}\n".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
