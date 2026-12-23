#!/usr/bin/env python3
"""Local dev server for the Teleprompter app.

Usage:  python3 serve.py [port]     (default 8000)

Serves this folder on http://localhost:<port> with correct MIME types
(including .webmanifest) and no-cache headers, so edits show up on refresh.
Camera/mic work on localhost without HTTPS. For your phone, deploy to
Netlify (HTTPS) — see README.md.
"""
import http.server
import socketserver
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "app"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json",
    ".webmanifest": "application/manifest+json",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".md": "text/markdown; charset=utf-8",
    ".toml": "text/plain; charset=utf-8",
    ".mp4": "video/mp4",
    ".webm": "video/webm",
}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def guess_type(self, path):
        ext = Path(path).suffix.lower()
        return MIME_TYPES.get(ext) or super().guess_type(path)

    def end_headers(self):
        # Dev server: never cache, so the service worker and app stay fresh.
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Permissions-Policy", "camera=(self), microphone=(self)")
        super().end_headers()


def main():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"Teleprompter dev server: http://localhost:{PORT}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
