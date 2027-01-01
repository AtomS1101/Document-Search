import json
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

from search import search


class LocalServer(SimpleHTTPRequestHandler):
	def do_POST(self):
		if self.path == '/api/search':
			contentLength = int(self.headers['Content-Length'])
			postData = self.rfile.read(contentLength)
			received = json.loads(postData.decode('utf-8'))
			print("Received:", received)
			result = search(received["query"])
			self.send_response(200)
			self.send_header('Content-Type', 'application/json')
			self.end_headers()
			self.wfile.write(json.dumps(result).encode('utf-8'))

server = HTTPServer(('localhost', 8000), LocalServer)
webbrowser.open("http://localhost:8000")
server.serve_forever()
