"""
Run with:
    python3 app.py
Then open http://127.0.0.1:5000 in a browser.
"""

from flask import Flask, render_template, request

app = Flask(__name__)

# Fictional test credentials
VALID_USERNAME = "testuser"
VALID_PASSWORD = "testpass123"


@app.route("/", methods=["GET"])
def login_page():
    """Show the Wi-Fi login form."""
    return render_template("login.html", message=None, success=None)


@app.route("/connect", methods=["POST"])
def connect():
    """Handle the login form submission."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Log what the server received
    print(f"[LEGIT PORTAL] Login attempt -> username={username!r} password={password!r}")

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        return render_template(
            "login.html",
            message="Connected successfully! You now have internet access.",
            success=True,
        )
    else:
        return render_template(
            "login.html",
            message="Incorrect username or password. Please try again.",
            success=False,
        )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
