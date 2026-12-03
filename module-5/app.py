from secrets import token_bytes
from threading import Lock

from flask import Flask, render_template, request, session

from dataman.logic import AnswerChecker
from dataman.store import MemoryStore


def create_app():
    app = Flask(__name__)
    app.secret_key = token_bytes(32)
    store = MemoryStore()
    checker = AnswerChecker(store)
    lock = Lock()
    feedback = {}

    @app.route("/", methods=["GET", "POST"])
    def index():
        with lock:
            if "round_id" not in session:
                session["round_id"] = checker.start_session("demo-learner", "demo-set")
            round_id = session["round_id"]
            state = checker.get_state(round_id)
            message = None
            if request.method == "POST" and not state["finished"]:
                if request.form.get("try_number") == str(state["try_number"]):
                    try:
                        answer = int(request.form.get("answer", ""))
                    except ValueError:
                        message = "Please enter a whole number. No attempt was used."
                    else:
                        result = checker.submit_answer(round_id, answer)
                        if "answer" in result:
                            feedback[round_id] = f"The correct answer is {result['answer']}."
                        elif result["correct"]:
                            feedback[round_id] = "Correct!"
                        else:
                            feedback[round_id] = "Incorrect. You have one more try."
                        state = checker.get_state(round_id)
            message = message or feedback.get(round_id)
            summary = checker.get_summary(round_id) if state["finished"] else None

        return render_template(
            "index.html", state=state, message=message,
            summary=summary,
        )

    return app


app = create_app()
