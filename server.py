import http.server
import socketserver

PORT = 5000
DIRECTORY = "."

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

with socketserver.TCPServer(("0.0.0.0", PORT), MyHandler) as httpd:
    print(f"Сервер запущен на порту {PORT}")
    print(f"Откройте http://0.0.0.0:{PORT} в браузере")
    httpd.serve_forever()
