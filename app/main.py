from flask import Flask, jsonify
import os, redis, time
from psycopg import connect

app = Flask(__name__)

@app.get("/health")
def health():
    return "OK", 200

@app.get("/")
def hello():
    return jsonify(msg="Hello from Flask behind Nginx!")

@app.get("/cache")
def cache():
    r = redis.Redis(host=os.getenv("REDIS_HOST","redis"),
                    port=int(os.getenv("REDIS_PORT","6379")),
                    decode_responses=True)
    r.set("uptime", str(time.time()), ex=60)
    return jsonify(cache_ping=r.ping(), example=r.get("uptime"))

@app.get("/db")
def db():
    dsn = os.getenv("DATABASE_URL")
    with connect(dsn) as conn:
        with conn.cursor() as cur:
            cur.execute("CREATE TABLE IF NOT EXISTS ping(ts TIMESTAMP DEFAULT now());")
            cur.execute("INSERT INTO ping DEFAULT VALUES;")
            cur.execute("SELECT count(*) FROM ping;")
            count = cur.fetchone()[0]
    return jsonify(rows=count)
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT","8080")))

