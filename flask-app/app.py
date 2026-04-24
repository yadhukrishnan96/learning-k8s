import os
import signal
import sys

import redis
from flask import Flask

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("APP_REDIS_PORT", 6379))

r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)


def handle_sigterm(signum, frame):
    print("Shutting down gracefully...")
    sys.exit(0)


# Register signal handler
signal.signal(signal.SIGTERM, handle_sigterm)


@app.route("/")
def counter():
    try:
        count = r.incr("hits")
    except redis.exceptions.ConnectionError:
        return "Redis not available\n", 500

    return f"Visits: {count}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
