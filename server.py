# server.py - เพิ่มส่วน git push
from flask import Flask, request, jsonify
from datetime import datetime
import os, json
import subprocess

app = Flask(__name__)
LOG_PATH = "logs/remote_log.json"

REPO_DIR = os.path.abspath(".")  # path ไปยัง repo ที่ clone มา

os.makedirs("logs", exist_ok=True)

if not os.path.exists(LOG_PATH):
    with open(LOG_PATH, "w") as f:
        json.dump([], f)

@app.route("/log", methods=["POST"])
def receive_log():
    data = request.get_json(force=True)
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "from": request.remote_addr,
        "data": data
    }

    # โหลด log เดิม
    with open(LOG_PATH, "r") as f:
        logs = json.load(f)

    logs.append(entry)

    with open(LOG_PATH, "w") as f:
        json.dump(logs, f, indent=2)

    print(f"📩 Received log from {request.remote_addr}")
    git_commit_push()

    return jsonify({"status": "ok", "received": entry}), 200

def git_commit_push():
    try:
        subprocess.run(["git", "add", "logs/remote_log.json"], cwd=REPO_DIR)
        subprocess.run(["git", "commit", "-m", "Update log"], cwd=REPO_DIR)
        subprocess.run(["git", "push", "origin", "main"], cwd=REPO_DIR)
        print("🚀 Log pushed to GitHub.")
    except Exception as e:
        print("❌ Git push failed:", e)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
