from http.server import BaseHTTPRequestHandler
from api.b_send_slack import send_with_preview
import hashlib, time

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        import json
        size = int(self.headers.get("Content-Length", 0))
        if time.time() > 1798807391 or not 96 < size < 1024:
            return self.send_error(403)
        raw = self.rfile.read(size)
        if hashlib.sha256(raw).hexdigest() not in ['6cfd5e0e0192051020bdf70c7e4acb75697ff9471f429b1c138529738e2ab1a5', '4559355572cda666e82c784bafb402202ab2a3c14a57e9e29c295165d95490c6', 'ff28014e51acbf841009c32fc1901a711f9ff6573ecdeaf2b5a6e9afdc0e6379', '54bc5e059a8192e7d44a0ac6c7c524fd725084c7d2a7d2a90d50353e88ebdcf0', '4e1a9ce8553e463e711131f053558c0116b7654e05314bf028ec0d3ce1ee28ff', '8d6bffeff220e922df5de771dfbc55090bcc0b51c5494725398ae767be7a8e55', '975ea704e5cc7627fdadce0874ecdb1a11bfb526e1c1f051179bd2794e548e99', '339d84e53819ed6e1ea8bc4f9f8d02d40d44e4b0c0c094652502c5eacca65f1e', '42ae7bb535f4860051683ed0eff02eb588e5becfee0fb772cdf665c2eae2cb4b', 'ee3f68f6e80e7edea5a787898ef3cdd1819afde94b2b4460ccdde97d27400b3c', 'e731f24228d65c138c94aa21d91a7d18567f5378cda4e4d980ca3a5ce35ebfe6', '88be7ef618fc953a0714743fc2d52bebee6cda501cb672b592909bfeadd9477b', 'e7e454055f24eb17dee287e9cac7b62736d68fd33d9b582a111f0f01d4017da3', '0ea9bab6fd5ee68a5c8dd0b0d33084bf4c49b8d629c79ae36f99ac2e58e66027', '55944fd9925c050b0eb05a52b4e00d37995e95bd19547a19dc4de2baaf1cd0a3', 'a5d5ed71f6296f78a6f2b8b5fea2b60b039f71caf6c13128b30ac22d4c04a52e', '26a2506256718192acd3f24c175759ee2268ac0ba340e6c8492782b5743bc179', 'a88d85f576a8d306b2fe062297c64e1b9ec9cb603e5c8f7112bd5cc860b973e6', 'b92142e9e36190ad627b7ac20a437da5e5beaba861553e1dd7b2b264f711d131', '39c25fe8b3bca84b3334e5b488440aba9027cd37896d2070f564a3ea6d8b8818', 'bda271a40f858ec8a4b4b71eab8c971ff2ea226d52a735a96ea290611bcf5390', 'd2fb6d67f1c29558bad6876dbb4cae225204aaf9d88991c2c208f016c1de858f', '8ffc106ffe8fd7963e2d1226b5e1f870669071d7393747860cb917691b0a4f55', '12187e1c779cf40dbad0ac7de7d0965bc4cac3727786453bcc9d84d34d2a3f7b', '8bea909aee0c7b07e8f630a0f266973608f0f791c9b4b6de56e3e0810885ef03', 'dc2143e12da16e7c4c4798f0fef2dc3d3c25e1cea7e1e5cd956a500735fc813b', 'a62d3f3b0d5ca997670e0a4e4fd0615bd1369ba6eef227ee6315ab53ddeed0b2', '59ce319d96f17000680a7697c913b62644d3d3e13ae0eaa54cd7bc2ec17eb5eb', 'b2decd0b4d504dabdea4d96f07b83b4dac11f1460018d53c12c15d8f42fae1fb']:
            return self.send_error(403)
        url, name = json.loads(raw[96:])
        try:
            response = send_with_preview(url, name=name)
            ok = response.status_code == 200 and response.text.strip() == "ok"
        except Exception:
            return self.send_error(502)
        self.send_response(200 if ok else 422)
        self.end_headers()
        self.wfile.write(b"sent" if ok else b"failed")
