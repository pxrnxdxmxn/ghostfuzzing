import http.server
import socketserver
import requests
import itertools

PROXIES = itertools.cycle([
    "http://proxy1:port",
    "http://proxy2:port",
    "http://proxy3:port",
])

def is_blocked(response):
    if response.status_code in (403, 429):
        return True
    block_words = ["captcha", "cloudflare", "access denied"]
    return any(w in response.text.lower() for w in block_words)

class ProxyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        global PROXIES

        target_url = f"http://{self.headers['Host']}{self.path}"

        while True:
            proxy = next(PROXIES)
            try:
                r = requests.get(target_url, proxies={"http": proxy, "https": proxy}, timeout=5)
                
                if is_blocked(r):
                    print(f"[!] Blocked by server on {proxy}, rotating...")
                    continue
                  
                self.send_response(r.status_code)
                for k, v in r.headers.items():
                    if k.lower() not in ["content-encoding", "transfer-encoding"]:
                        self.send_header(k, v)
                self.end_headers()
                self.wfile.write(r.content)
                print(f"[+] OK via {proxy}")
                return

            except Exception as e:
                print(f"[!] Proxy error on {proxy}: {e}, switching...")
                continue

PORT = 8080
with socketserver.TCPServer(("", PORT), ProxyHandler) as httpd:
    print(f"[+] Proxy rotator started on port {PORT}")
    httpd.serve_forever()
