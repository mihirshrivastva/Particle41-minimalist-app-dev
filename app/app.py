from flask import Flask, request, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    # Prefer X-Forwarded-For (behind proxies/load balancers), fallback to remote_addr
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ts = datetime.now(timezone.utc).astimezone().isoformat()
    return jsonify({"timestamp": ts, "ip": ip})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
