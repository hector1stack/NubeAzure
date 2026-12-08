from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Endpoint que consulta el livenessProbe de Kubernetes
        if self.path == "/health":
            self.responder(b"ok")
        else:
            self.responder(b"hola mundo")

    def responder(self, cuerpo):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(cuerpo)

print("Servidor escuchando en el puerto 8080...")
# Atiende cada petición en su propio hilo: una conexión lenta no bloquea /health
ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
