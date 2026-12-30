from flask import Flask
import os

app = Flask(__name__)
COUNT_FILE = "/data/visits.txt"

@app.route("/")
def home():
    os.makedirs("/data", exist_ok=True)
    try:
        with open(COUNT_FILE) as f:
            count = int(f.read())
    except (FileNotFoundError, ValueError):
        count = 0
    count += 1
    with open(COUNT_FILE, "w") as f:
        f.write(str(count))
    return f"Hello from Docker! This page has been visited {count} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)