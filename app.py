from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"""Automated Web Application Deployment on AWS EC2

This simple web application is containerised with Docker and deployed
on an AWS EC2 Linux instance.

Pipeline: GitHub -> Jenkins -> Docker -> Ansible -> AWS EC2
Built by Sudeep N as a DevOps learning project.
"""
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Keep container logs readable.
        print("%s - %s" % (self.address_string(), format % args), flush=True)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 80), Handler)
    print("Server listening on port 80", flush=True)
    server.serve_forever()
