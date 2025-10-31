API Scheduler

Objective
This script schedules API calls to [ifconfig.co](https://ifconfig.co) at specified timestamps throughout the day

How It Works
Accepts a list of timestamps (HH:MM:SS) via command line
Waits until each timestamp and sends concurrent API requests if multiple calls share the same time
Logs each request’s success or failure in 'api_scheduler.log'

Design
Concurrency:Used 'ThreadPoolExecutor' for simultaneous API calls
Waiting:Implemented custom 'wait_until()' to control scheduling
Error Handling:Wrapped all API calls in 'try/except' with logging
Configuration:API endpoint and log file are stored in `config.py

API Scheduler with Multithreading
Objective
At 12:00AM each morning, you are provided with a list of timestamps for that day  
These timestamps in 24-hour format 'HH:MM:SS',may include duplicate values  

Your task is to create a Python script that:
Sends an API call to [ifconfig.co](https://ifconfig.co) at each timestamp (with precision down to seconds).
Executes multiple API calls concurrently if they share the same timestamp.
Logs success/failure results for every API call with precise timestamps.

About ifconfig.co
The service returns your public IP address when accessed from a command-line tool like Python’s urllib
When accessed from a browser,it shows formatted info about your network,but in this project,we only use it as a simple text API returning an IP string.

Key Design Decisions
1.Multithreading
If multiple timestamps are the same (e.g.,'13:45:09,13:45:09,13:45:09')the script launches separate threads to send all API calls simultaneously.
This ensures that concurrent requests are handled in real-time instead of sequentially.

2.Grouping Duplicates
Timestamps are grouped by value so the scheduler waits for each unique second once then executes all API calls for that second in parallel threads.

3.Logging
Both console output and file logs scheduler.log capture:
Execution timestamp
API call result (success/failure)
URL used

Input:
python api_scheduler.py "09:15:25,11:58:23,13:45:09,13:45:09,13:45:09,17:22:00,17:22:00"
Output:
Log file or console output showing the execution of API calls:
2025-01-01 09:15:25: Successfully called API at ifconfig.co
2025-01-01 11:58:23: Successfully called API at ifconfig.co
2025-01-01 13:45:09: Successfully called API at ifconfig.co
2025-01-01 17:22:00: Successfully called API at ifconfig.co
...
Testing
Run:
python tests.py




















