import http.server
import socketserver
import urllib.request

PORT = 8080  # Port where proxy will listen

class Proxy(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        try:
            print(f"Fetching: {self.path}")
            with urllib.request.urlopen(self.path) as response:
                self.send_response(response.status)
                for header, value in response.getheaders():
                    self.send_header(header, value)
                self.end_headers()
                self.wfile.write(response.read())
        except Exception as e:
            self.send_error(500, f"Error: {e}")

# Start server
with socketserver.TCPServer(("", PORT), Proxy) as httpd:
    print(f"Serving HTTP proxy on port {PORT}...")
    httpd.serve_forever()
