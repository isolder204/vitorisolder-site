"""Servidor local que imita o Netlify: endereços sem .html, _redirects 301 e 404.html."""
import http.server, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REDIR = {}
for line in open(os.path.join(ROOT, '_redirects')):
    p = line.split()
    if len(p) >= 2 and not line.startswith('#'):
        REDIR[p[0]] = p[1]

HDRS = []
if os.path.exists(os.path.join(ROOT, '_headers')):
    for line in open(os.path.join(ROOT, '_headers')):
        if line.startswith('  ') and ':' in line and not line.strip().startswith('Cache-Control'):
            k, v = line.strip().split(':', 1); HDRS.append((k, v.strip()))
        elif line.strip().startswith('/') and line.strip() != '/*':
            break

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def do_GET(self):
        path, _, qs = self.path.partition('?')
        if path in REDIR:
            self.send_response(301); self.send_header('Location', REDIR[path] + ('?' + qs if qs else '')); self.end_headers(); return
        fs = os.path.join(ROOT, path.lstrip('/'))
        if not os.path.splitext(path)[1] and not os.path.isfile(os.path.join(fs, 'index.html')) and os.path.isfile(fs.rstrip('/') + '.html'):
            self.path = path.rstrip('/') + '.html' + ('?' + qs if qs else '')
        elif path != '/' and not os.path.exists(fs):
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            self.wfile.write(open(os.path.join(ROOT, '404.html'), 'rb').read()); return
        super().do_GET()
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        for k, v in HDRS: self.send_header(k, v)
        super().end_headers()
    def do_POST(self):  # simula o recebimento do Netlify Forms
        self.send_response(200); self.end_headers()

http.server.ThreadingHTTPServer(('', int(sys.argv[1]) if len(sys.argv) > 1 else 3456), H).serve_forever()
