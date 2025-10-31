import datetime
import urllib.request
import concurrent.futures

API_URL = "https://ifconfig.co"
LOG_FILE = "api_scheduler.log"

def call_api(timestamp):
    try:
        with urllib.request.urlopen(API_URL, timeout=10) as response:
            ip = response.read().decode().strip()
            now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"{now_str}: Successfully called API at {API_URL}")
            return True
    except Exception as e:
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"{now_str}: Failed to call API at {API_URL} - {e}")
        return False

def run_scheduler(timestamps):
    unique_timestamps = sorted(set(timestamps))
    for t in unique_timestamps:
        call_api(t)

if __name__ == "__main__":
    timestamps = ["09:15:25","11:58:23","13:45:09","13:45:09","13:45:09","17:22:00","17:22:00"]
    run_scheduler(timestamps)