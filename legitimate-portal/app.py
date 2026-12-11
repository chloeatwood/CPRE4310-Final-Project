"""
Run with:
    python3 app.py
Then open http://127.0.0.1:5000 in a browser.
"""

import argparse
import ssl

from flask import Flask, render_template, request

app = Flask(__name__)
app.config["TRUSTED_HOSTS"] = ["127.0.0.1", "localhost"]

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


def main():
    parser = argparse.ArgumentParser(description="Run the local course portal.")
    parser.add_argument("--cert", help="PEM certificate for HTTPS on port 8443")
    parser.add_argument("--key", help="PEM private key for the certificate")
    args = parser.parse_args()

    if bool(args.cert) != bool(args.key):
        parser.error("--cert and --key must be provided together")

    tls = None
    if args.cert:
        tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        tls.minimum_version = ssl.TLSVersion.TLSv1_2
        try:
            tls.load_cert_chain(args.cert, args.key)
        except (OSError, ssl.SSLError) as error:
            parser.error(f"could not load the TLS certificate and key: {error}")

    app.run(host="127.0.0.1", port=8443 if tls else 5000, ssl_context=tls)


if __name__ == "__main__":
    main()
