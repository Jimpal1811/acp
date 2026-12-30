import json
import os
from pathlib import Path
from flask import Flask, Response, jsonify, render_template, request

app = Flask(__name__)

DATA_PATH = Path(__file__).resolve().parent / "data" / "comparison.json"


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/favicon.ico", methods=["GET"])
def favicon():
    return Response(status=204)


@app.route("/", methods=["GET"])
def dashboard():
    data = load_data()
    return render_template("index.html", data=data)


@app.route("/api/student", methods=["GET"])
def get_students():
    data = load_data()
    student_id = request.args.get("id")
    students = data["students"]
    if student_id:
        match = [s for s in students if s["id"].lower() == student_id.lower()]
        return jsonify({"count": len(match), "students": match})
    return jsonify({
        "course": "BSCS11804 - ACP",
        "semester": 8,
        "service_model": "PaaS (Render)",
        "count": len(students),
        "students": students,
    })


@app.route("/api/comparison", methods=["GET"])
def get_comparison():
    data = load_data()
    return jsonify({
        "course": data["course"],
        "service_model_selected": data["service_model_selected"],
        "comparison": data["comparison"],
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "acp-large-demo"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug_mode = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
