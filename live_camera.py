import cv2
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

out = Path.home() / "week11/pnp_retake"
out.mkdir(parents=True, exist_ok=True)

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

latest = None

names = [
    "remote_50cm", "mug", "stapler",
    "mixed_1", "mixed_2"
]

page = """
<html>
<body style="background:#171717;color:white;text-align:center;font-family:Arial">
<h1>Group 10 - Live Camera</h1>
<img id="camera" width="640" height="480">
<p>
<select id="name">
<option>remote_50cm</option>
<option>mug</option>
<option>stapler</option>
<option>mixed_1</option>
<option>mixed_2</option>
</select>
<button onclick="capture()">Capture Photo</button>
</p>
<p id="status"></p>
<script>
const camera = document.getElementById('camera');
function refresh() {
    camera.src = '/frame?' + Date.now();
}
camera.onload = () => setTimeout(refresh, 100);
camera.onerror = () => setTimeout(refresh, 500);
refresh();

async function capture() {
    const name = document.getElementById('name').value;
    const response = await fetch('/save/' + name, {
        method: 'POST'
    });
    document.getElementById('status').innerText =
        await response.text();
}
</script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def send_data(self, data, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        global latest

        if self.path.startswith("/frame?"):
            for _ in range(3):
                cap.grab()

            ok, frame = cap.read()

            if ok:
                success, jpg = cv2.imencode(".jpg", frame)
                if success:
                    latest = jpg.tobytes()
                    self.send_data(latest, "image/jpeg")
                    return

            self.send_data(b"Camera unavailable", "text/plain", 503)
        else:
            self.send_data(page.encode(), "text/html")

    def do_POST(self):
        name = self.path.removeprefix("/save/")

        if name in names and latest is not None:
            path = out / f"{name}.jpg"
            path.write_bytes(latest)
            self.send_data(f"Saved: {name}.jpg".encode(), "text/plain")
        else:
            self.send_data(b"Capture failed", "text/plain", 400)

    def log_message(self, *args):
        pass

print("Live camera started on port 8765", flush=True)

try:
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
finally:
    cap.release()
