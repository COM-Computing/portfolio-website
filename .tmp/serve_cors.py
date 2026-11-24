import http.server
import socketserver
import os

os.chdir(r"C:\Users\Corey\Workspace\corey-portfolio\.tmp")

class H(http.server.SimpleHTTPRequestHandler):
    def send_response_only(self, code, message=None):
        super().send_response_only(code, message)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

with socketserver.TCPServer(("127.0.0.1", 8765), H) as s:
    s.serve_forever()
