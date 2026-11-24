# Legitimate Wi-Fi Portal (Task 1)

A local Flask app simulating a genuine Wi-Fi captive portal login page for the
CPRE4310 Captive Portal Spoofing project. This is the reference design that
the fake portal (Task 2) is built to resemble.

## Folder structure

```
legitimate/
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
   pip install flask
   ```

## Running it

From inside the `legitimate/` folder, run:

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