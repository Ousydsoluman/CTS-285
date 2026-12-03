from pathlib import Path
from threading import Lock

from flask import Flask, render_template

from dataman.json_store import JsonFileStore

app = Flask(__name__)
app.config["STORE_PATH"] = Path(__file__).with_name("dataman_store.json")
store_lock = Lock()


@app.get("/")
def home():
    return "DataMan is running in Flask."


@app.get("/report")
def report():
    with store_lock:
        store = JsonFileStore(app.config["STORE_PATH"])
        session_id = next(iter(store.sessions), None)
        attempts = store.get_attempts(session_id) if session_id else []
    return render_template("report.html", attempts=attempts)
