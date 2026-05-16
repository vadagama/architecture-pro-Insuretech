import os
import socket
from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
POD_ID = os.environ.get("HOSTNAME", socket.gethostname())

REQUESTS = Counter(
    "http_requests_total",
    "Total HTTP requests for pod id endpoint",
    ["pod"],
)


@app.route("/")
def index():
    REQUESTS.labels(pod=POD_ID).inc()
    if os.environ.get("MEMORY_PRESSURE", "1") == "1":
        _pressure.append(bytearray(1024 * 1024))
        if len(_pressure) > 25:
            _pressure.pop(0)
    return POD_ID + "\n"


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


_pressure = []

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
