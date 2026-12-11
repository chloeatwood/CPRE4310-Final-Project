# Legitimate Wi-Fi Portal (Task 1)

A local Flask app simulating a genuine Wi-Fi captive portal login page for the
CPRE4310 Captive Portal Spoofing project. This is the reference design that
the fake portal (Task 2) is built to resemble.

## Folder structure

```
legitimate-portal/
├── app.py
├── templates/
│   └── login.html
└── static/
    └── style.css
```

## Setup

1. Make sure you have Python 3 installed.
2. Install Flask:
   ```
   python3 -m pip install -r requirements.txt
   ```

## Running it

From inside the `legitimate-portal/` folder, run:

```
python3 app.py
```

You should see output ending in:

```
* Running on http://127.0.0.1:5000
```

Leave that terminal window open, then open **http://127.0.0.1:5000** in your
browser.

## Test credentials

| Username | Password     |
|----------|--------------|
| testuser | testpass123  |

Logging in with these shows a green "Connected successfully" message.
Anything else shows a red error message.

## Task 5 HTTPS defense

Run these commands from the repository root to make a short-lived development
certificate for `localhost` and `127.0.0.1`. Keep the key in a private temporary
directory and use the certificate only for this local lab.

```sh
LAB_TLS_DIR=$(mktemp -d)
openssl req -x509 -newkey rsa:2048 -sha256 -nodes -days 7 \
  -keyout "$LAB_TLS_DIR/portal.key" -out "$LAB_TLS_DIR/portal.crt" \
  -subj '/CN=localhost' -addext 'subjectAltName=DNS:localhost,IP:127.0.0.1' \
  -addext 'basicConstraints=critical,CA:FALSE' -addext 'extendedKeyUsage=serverAuth'
python3 legitimate-portal/app.py --cert "$LAB_TLS_DIR/portal.crt" --key "$LAB_TLS_DIR/portal.key"
```

Copy the certificate path from the first terminal into the command below and
run it in a second terminal. `--cacert` trusts that certificate for this request
and keeps hostname verification enabled. A separate terminal can serve the
HTTP baseline with `python3 legitimate-portal/app.py`.

```sh
curl --cacert /path/to/portal.crt 'https://127.0.0.1:8443/?sample=task5-transport-marker'
curl 'http://127.0.0.1:5000/?sample=task5-transport-marker'
python3 detection/detector.py --demo
```

In Wireshark, capture on the loopback interface (`lo0` on macOS or `lo` on Linux)
with capture filter `tcp port 5000 or tcp port 8443`. Run both requests while
capturing. Use display filters `tcp.port == 5000` and `tcp.port == 8443` to compare.
On port 5000, Follow TCP Stream shows the marker. On port 8443, inspect the TLS
handshake and encrypted application records without loading TLS session keys.
If Wireshark does not automatically identify TLS on port 8443, use **Decode As**
and select **TLS** for that port. The marker is ordinary test data.

| Case | Expected packet evidence | Detector result |
| --- | --- | --- |
| HTTP baseline on port 5000 | The marker is readable in the request. | Configured origin with a plaintext HTTP warning. |
| HTTPS defense on port 8443 | TLS records carry application data and the marker is unreadable in the capture. | Configured origin. Verify the certificate in the client. |
| HTTPS URL at an unexpected hostname | Offline URL check only. | Untrusted hostname and origin. |

TLS protects the connection to the hostname verified by the client. A
different hostname can also have a valid certificate, which is why the detector
independently compares the URL’s scheme, hostname, and port with the configured
origin. Flask rejects requests addressed to an unexpected host on the legitimate
server. The URL detector performs no network requests.

References [TLS 1.3 (RFC 8446)](https://www.rfc-editor.org/rfc/rfc8446.html),
[TLS service identity (RFC 9525)](https://www.rfc-editor.org/rfc/rfc9525.html),
[Flask trusted hosts](https://flask.palletsprojects.com/en/stable/config/#TRUSTED_HOSTS),
and [Wireshark TLS analysis](https://wiki.wireshark.org/TLS).
