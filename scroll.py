import time
import subprocess
from datetime import datetime

DURATION = 120 * 60  # 2 hours
APP_INTERVAL = 300  # 5 minutes per app
ACTION_INTERVAL = 5 # 5 seconds for "activity"

APPS = ["Chrome", "Notes", "Cursor", "Antigravity", "Visual Studio Code"]

def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

def run_applescript(script):
    subprocess.run(["osascript", "-e", script], check=False)

def focus_app(app):
    run_applescript(f'tell application "{app}" to activate')
    log(f"Switched to {app}")

def act_alive():
    """Simulates a small scroll down and then up to show activity."""
    script = '''
    tell application "System Events"
        key code 125 -- Down arrow
        delay 0.1
        key code 126 -- Up arrow
    end tell
    '''
    run_applescript(script)

def notify(message):
    run_applescript(f'display notification "{message}" with title "Focus Assistant"')

def run_session():
    start_time = time.time()
    app_idx = 0

    notify("30 min session started 🚀")

    while time.time() - start_time < DURATION:
        current_app = APPS[app_idx % len(APPS)]
        focus_app(current_app)
        notify(f"Focusing on: {current_app}")

        # Sub-loop for the 5-minute window per app
        app_start = time.time()
        while time.time() - app_start < APP_INTERVAL:
            time.sleep(ACTION_INTERVAL)
            act_alive()
            # Optional: log(".") # Uncomment to see a heartbeat in terminal
        
        app_idx += 1

    notify("Session completed ✅")
    log("Done.")

if __name__ == "__main__":
    run_session()