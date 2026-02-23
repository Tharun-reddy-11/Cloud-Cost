import os
import csv

# ---------------------------------
# Initialize log file (write header once)
# ---------------------------------
def initialize_log(file_path="data/logs.csv"):
    os.makedirs("data", exist_ok=True)

    # If file does not exist OR is empty → write header
    if not os.path.exists(file_path) or os.stat(file_path).st_size == 0:
        with open(file_path, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["CPU", "Memory", "Network", "Requests", "Anomaly"])
        print("Log file initialized with header.")
    else:
        print("Log file already exists. Appending data...")

# ---------------------------------
# Log system metrics
# ---------------------------------
def log_metrics(file_path, state, is_anomaly):
    with open(file_path, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            state[0],   # CPU
            state[1],   # Memory
            state[2],   # Network
            state[3],   # Requests
            is_anomaly
        ])