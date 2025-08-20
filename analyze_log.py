import re

threshold = 10  # seconds
logfile = r"C:\Users\admin\Desktop\logr\teamchat_app.txt"

with open(logfile, "r") as f:
    for line in f:
        # Always catch warnings/errors
        if "error" in line.lower() or "warning" in line.lower():
            print("[WARNING/ERROR]", line.strip())
        
        # Check for file transfers with duration
        match = re.search(r"(\d+)s", line)
        if match:
            duration = int(match.group(1))
            if duration > threshold:
                print("[SLOW TRANSFER]", line.strip())
