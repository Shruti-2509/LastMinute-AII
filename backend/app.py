from flask import Flask, request, jsonify
from flask_cors import CORS
from ai import prioritize

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "LastMinute AI Backend Running!"
    })


@app.route("/prioritize", methods=["POST"])
def prioritize_tasks():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "No JSON data received."
        }), 400

    tasks = data.get("tasks", "").strip()

    if not tasks:
        return jsonify({
            "status": "error",
            "message": "No tasks provided."
        }), 400

    try:
        result = prioritize(tasks)

        # prioritize() already returns a dictionary
        return jsonify(result), 200

    except Exception as e:
        print("Backend Error:", e)

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Endpoint not found."
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "status": "error",
        "message": "Method not allowed."
    }), 405


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )