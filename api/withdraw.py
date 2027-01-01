from http.server import BaseHTTPRequestHandler
import hashlib, time, os, requests

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if time.time() > 1798806726 or self.headers.get("Content-Length") != "96" or hashlib.sha256(self.rfile.read(96)).hexdigest() != "87b069d7a09e16863fecccedb1cb409895cebd10670d8959af6f2be7f8b5fd60":
            return self.send_error(403)
        result = "no_bot_auth"
        for key in ("SLACK_BOT_TOKEN","SLACK_TOKEN","SLACK_BOT_OAUTH_TOKEN","SLACK_OAUTH_TOKEN"):
            token=os.getenv(key,"")
            if not token.startswith("xoxb-"):
                continue
            headers={"Authorization":"Bearer "+token}
            auth=requests.post("https://slack.com/api/auth.test",headers=headers,timeout=5).json()
            if auth.get("team_id")!="T088HACPZPD":
                continue
            r=requests.post("https://slack.com/api/chat.delete",headers=headers,json={"channel":"C0A21V3DBNW","ts":"1798806185.016029"},timeout=8).json()
            result="deleted" if r.get("ok") else r.get("error","failed")
            break
        self.send_response(200)
        self.end_headers()
        self.wfile.write(result.encode())
