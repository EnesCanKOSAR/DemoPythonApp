from http.server import HTTPServer, BaseHTTPRequestHandler


def topla(a, b):
    return a + b


class Sunucu(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()

        mesaj = f"Deployment başarılı! 5 + 3 = {topla(5, 3)}"

        self.wfile.write(mesaj.encode("utf-8"))


if __name__ == "__main__":
    sunucu = HTTPServer(("0.0.0.0", 8000), Sunucu)
    sunucu.serve_forever()