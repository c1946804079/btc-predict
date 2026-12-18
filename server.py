import os
from http.server import SimpleHTTPRequestHandler, HTTPServer
os.chdir(os.path.dirname(__file__))
HTTPServer(('0.0.0.0', int(os.environ.get('PORT',10000))), SimpleHTTPRequestHandler).serve_forever()
