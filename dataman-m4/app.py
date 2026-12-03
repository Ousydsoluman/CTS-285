from pathlib import Path
from threading import Lock

from flask import Flask, render_template, request

from dataman.json_store import JsonFileStore
from dataman.logic import AnswerChecker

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


@app.route("/practice", methods=["GET", "POST"])
def practice():
    with store_lock:
        store = JsonFileStore(app.config["STORE_PATH"])
        checker = AnswerChecker(store)
        session_id = next(iter(store.sessions), None)
        state = (
            checker.get_state(session_id) if session_id
            else {"finished": False, "prompt": store.get_problem("p1")["prompt"], "try_number": 1}
        )
        message = None
        if request.method == "POST" and not state["finished"]:
            try:
                answer = int(request.form.get("answer", ""))
            except ValueError:
                message = "Enter a whole number. No attempt was used."
            else:
                if session_id is None:
                    session_id = checker.start_session("demo-learner", "demo-set")
                result = checker.submit_answer(session_id, answer)
                store.save()
                state = checker.get_state(session_id)
                if result["correct"]:
                    message = "Correct."
                elif result["retry_allowed"]:
                    message = "Not yet. Try again."
                else:
                    message = f"The answer is {result['answer']}."
    return render_template("practice.html", state=state, message=message)


@app.route("/bank", methods=["GET", "POST"])
def bank():
    with store_lock:
        store = JsonFileStore(app.config["STORE_PATH"])
        message = None
        if request.method == "POST":
            checker = AnswerChecker(store)
            try:
                checker.add_problem_to_set("bank", request.form.get("problem_id", "").strip().lower())
            except ValueError as error:
                message = str(error)
            except KeyError:
                message = "Choose a problem ID from the catalog."
            else:
                store.save()
                message = "Problem added."
        members = [store.get_problem(problem_id) for problem_id in store.get_set("bank")]
    return render_template("bank.html", members=members, message=message)
