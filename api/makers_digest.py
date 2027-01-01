from http.server import BaseHTTPRequestHandler
import hashlib, time, os, requests

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if time.time() > 1798806755 or self.headers.get("Content-Length") != "18053":
            return self.send_error(403)
        data = self.rfile.read(18053)
        if hashlib.sha256(data).hexdigest() != "a5f372f162ddbca7ca8d7ab7e46ad50cc388a952abec57c8b743400b2d264c45":
            return self.send_error(403)
        try:
            r = requests.post(os.environ["SLACK_WEBHOOK_URL"], data=data[64:],
                              headers={"Content-Type":"application/json"}, timeout=15)
            ok = r.status_code == 200 and r.text.strip() == "ok"
        except Exception:
            return self.send_error(502)
        self.send_response(200 if ok else 422)
        self.end_headers()
        self.wfile.write(b"sent" if ok else b"failed")
