from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os

class PrankPortalHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # 1. Define your local server's IP and port (Change this to your Hotspot Gateway IP)
        # Often 192.168.43.1 for Android hotspots or 172.20.10.1 for iPhones
        SERVER_IP = "10.42.0.1" 
        PORT = 80
        TARGET_URL = f"http://{SERVER_IP}:{PORT}/index.html"

        # 2. Allow the browser to freely fetch your HTML and your face image
        # Change 'my_face.jpg' to match your actual image filename
        allowed_files = ["/index.html", "/background.jpg", "/favicon.ico"]
        
        if self.path in allowed_files:
            # Let SimpleHTTPRequestHandler serve the file normally from the folder
            super().do_GET()
            return

        # 3. Catch-all: Redirect every other background check or URL to your index.html
        print(f"[Redirecting] Hijacked request for {self.path} -> Sending to prank page.")
        self.send_response(302)
        self.send_header("Location", TARGET_URL)
        self.end_headers()

if __name__ == "__main__":
    # Bind to all interfaces so hotspot clients can reach it
    address = ("0.0.0.0", 80)
    print(f"Prank Portal active! Serving on port {address[1]}")
    try:
        ThreadingHTTPServer(address, PrankPortalHandler).serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")