from flask import Flask
import redis
import psycopg2
import os

app = Flask(__name__)

# Config Redis
REDIS_HOST = os.getenv('REDIS_HOST', 'redis')
redis_client = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

# Config DB
DB_HOST = os.getenv('DB_HOST', 'db')
DB_NAME = os.getenv('POSTGRES_DB', 'testdb')
DB_USER = os.getenv('POSTGRES_USER', 'user')
DB_PASS = os.getenv('POSTGRES_PASSWORD', 'password')

@app.route('/')
def status():
    # Test Redis
    try:
        redis_client.incr('hits')
        hits = redis_client.get('hits')
        redis_status = f"Connected! Hits: {hits}"
    except Exception as e:
        redis_status = f"Error: {e}"

    # Test DB
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        cur = conn.cursor()
        cur.execute('SELECT version()')
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        db_status = f"Connected! Version: {db_version}"
    except Exception as e:
        db_status = f"Error: {e}"

    return f"""
    <h1>Orchestration Status</h1>
    <p><b>Redis:</b> {redis_status}</p>
    <p><b>Database:</b> {db_status}</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
