from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET"])
def login_page():
    return render_template(
        "login.html",
        message=None,
        success=None
    )


@app.route("/connect", methods=["POST"])
def connect():

    if request.content_length not in (None, 0) or request.query_string:
        return "Invalid demonstration request.", 400

    print("[TASK 2] Login submission received.", flush=True)
    print("[TASK 2] Connection simulated without authentication.", flush=True)

    return render_template(
        "login.html",
        message="Connected successfully! You now have internet access.",
        success=True
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)