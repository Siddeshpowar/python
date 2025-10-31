import datetime
import logging
import urllib.request
import concurrent.futures
import time
from config import API_URL, LOG_FILE

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def call_api(timestamp: str):
    try:
        with urllib.request.urlopen(API_URL, timeout=10) as response:
            ip = response.read().decode().strip()
            logging.info(f"{timestamp} - Successfully called API. IP: {ip}")
            print(f"{timestamp}: Successfully called API. IP: {ip}")
    except Exception as e:
        logging.error(f"{timestamp} - Failed to call API: {e}")
        print(f"{timestamp}: Failed to call API: {e}")

def wait_until(target_time: datetime.datetime):
    while True:
        now = datetime.datetime.now()
        if now >= target_time:
            return
        time.sleep(0.5)

def group_timestamps(timestamps):
    groups = {}
    for t in timestamps:
        groups[t] = groups.get(t, 0) + 1
    return groups

def generate_test_timestamps(n=5, interval_seconds=3):
    base = datetime.datetime.now() + datetime.timedelta(seconds=5)
    timestamps = []
    for i in range(n):
        t = (base + datetime.timedelta(seconds=i * interval_seconds)).strftime("%H:%M:%S")
        timestamps.append(t)
    return ",".join(timestamps)
