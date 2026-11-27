# Task 2 — Local captive portal spoofing simulation

This classroom demonstration uses the Task 1 layout and a fixed fictional invalid credential pair. The visible lab label distinguishes the simulation. The read-only fields have no HTML names, so the form does not transmit credential values. The server neither reads nor stores credentials. The log reports a simulated event only. No actual Wi-Fi connection is made.

## Windows setup

From the project root, open PowerShell and run:

```powershell
py -m pip install flask
cd legitimate-portal
py app.py
```

Open http://127.0.0.1:5000. Keep the terminal running. In another PowerShell window opened at the project root, run:

```powershell
cd fake-portal
py app.py
```

Open http://127.0.0.1:5001.

## Demonstration

1. On port 5000, submit the fictional valid pair `testuser` / `testpass123`; expect success.
2. On port 5000, submit the fictional invalid pair `demo_user` / `demo_pass456`; expect an error.
3. On port 5001, observe the same fictional invalid pair already displayed in read-only fields. Click Connect; expect the simulated success message.
4. Show the Task 2 terminal output reporting the simulated submission and skipped validation.
5. Capture screenshots of both login pages with URL bars visible, the legitimate rejection, simulated success and Task 2 terminal output.

The actual result is a simulation of a misleading success response and the risk of credential exposure, not real credential harvesting. Task 1's original app logs plaintext test credentials; do not enter real credentials in either app. The original Task 1 HTML references Google Fonts, while Task 2 has no external font requests.
