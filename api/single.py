from http.server import BaseHTTPRequestHandler
from api.b_send_slack import send_with_preview
import hashlib, time

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if time.time() > 1798806912 or self.headers.get("Content-Length") != "96" or hashlib.sha256(self.rfile.read(96)).hexdigest() != "089a096f56e30c5576d3923695e9ec151d12c424dcd8796d3b54bda02b2aa340":
            return self.send_error(403)
        try:
            response = send_with_preview("https://note.com/nero1014/n/nadb384ccb289", name="根路銘啓")
            ok = response.status_code == 200 and response.text.strip() == "ok"
        except Exception:
            return self.send_error(502)
        self.send_response(200 if ok else 422)
        self.end_headers()
        self.wfile.write(b"sent" if ok else b"failed")
