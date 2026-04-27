import os
import socket

import redis
from flask import Flask

app = Flask(__name__)

# config z env
redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("REDIS_PORT", 6379))
app_port = int(os.getenv("APP_PORT", 5000))

# redis client
r = redis.Redis(host=redis_host, port=redis_port)


@app.route("/")
def home():
    count = r.incr("hits")
    hostname = socket.gethostname()
    return f"Hello from {hostname} 🚀 — visited {count} times"

@app.route("/health")
def health():
    try:
        r.ping()
        return {"status": "ok"}
    except:
        return {"status": "redis error"}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=app_port)