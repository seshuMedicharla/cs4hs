import time
from datetime import datetime
import os

def banner():
    print("=" * 40)
    print("      SESHU MEDICHARLA")
    print("=" * 40)

while True:
    # Clear screen (works on Windows, macOS, Linux)
    os.system('cls' if os.name == 'nt' else 'clear')

    banner()

    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    current_date = now.strftime("%Y-%m-%d")

    print(f"\nDate : {current_date}")
    print(f"Time : {current_time}")

    time.sleep(1)
