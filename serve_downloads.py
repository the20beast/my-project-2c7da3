import http.server
import socketserver
import os
import urllib.parse

PORT = 8080

class DownloadHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            self.path = "/download.html"
        return super().do_GET()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        if self.path.endswith((".png", ".jpg")) and "preview" not in self.path:
            pass
        super().end_headers()

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), DownloadHandler) as httpd:
    print(f"Serving download page on 0.0.0.0:{PORT}", flush=True)
    httpd.serve_forever()
