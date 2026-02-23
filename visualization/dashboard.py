import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# File path
FILE_PATH = "data/logs.csv"

plt.style.use("seaborn-v0_8-darkgrid")

fig, ax = plt.subplots(figsize=(12,6))

def update(frame):
    ax.clear()

    try:
        data = pd.read_csv(FILE_PATH)

        # Convert anomaly column to boolean
        data["Anomaly"] = data["Anomaly"].astype(str) == "True"

        # Plot main metrics
        ax.plot(data["CPU"], label="CPU Usage", linewidth=2)
        ax.plot(data["Memory"], label="Memory Usage", linewidth=2)
        ax.plot(data["Requests"]/20, label="Requests (scaled)", linewidth=2)

        # Highlight anomalies
        anomalies = data[data["Anomaly"] == True]
        ax.scatter(anomalies.index,
                   anomalies["CPU"],
                   color="red",
                   s=80,
                   label="Anomaly")

        # Threshold line
        ax.axhline(y=80, color='red', linestyle='--', alpha=0.6, label="Risk Threshold")

        # Calculate anomaly rate
        anomaly_rate = (data["Anomaly"].sum() / len(data)) * 100

        ax.set_title("AI-Based Cloud Monitoring Dashboard", fontsize=16)
        ax.set_xlabel("Time Step")
        ax.set_ylabel("Metric Value")
        ax.legend(loc="upper left")

        # Display summary box
        ax.text(0.02, 0.95,
                f"Total Records: {len(data)}\nAnomaly Rate: {anomaly_rate:.2f}%",
                transform=ax.transAxes,
                fontsize=10,
                verticalalignment='top',
                bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

    except Exception as e:
        ax.text(0.5, 0.5, "Waiting for data...",
                horizontalalignment='center',
                verticalalignment='center')

# Live updating every 2 seconds
ani = FuncAnimation(fig, update, interval=2000)

plt.tight_layout()
plt.show()