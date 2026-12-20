"""Tiny dependency-free HTTP health API for local container and orchestration learning."""
import json,os
from urllib.parse import urlsplit
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
def response(path):
    path=urlsplit(path).path
    if path in ("/healthz","/readyz"): return 200,{"status":"ok"}
    if path=="/": return 200,{"service":"cloud-native-service-lab","version":"1.0.0"}
    return 404,{"error":"not found"}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code,payload=response(self.path)
        body=json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
if __name__=="__main__":
    host=os.environ.get("HOST","127.0.0.1")
    port=int(os.environ.get("PORT","8080"))
    with ThreadingHTTPServer((host,port),Handler) as server:
        server.serve_forever()
