def send_alert(state):
    print("\n⚠ ALERT: Abnormal Cloud Activity Detected!")
    print(f"CPU: {state[0]}%")
    print(f"Memory: {state[1]}%")
    print(f"Instances: {state[2]}")
    print(f"Cost: ₹{state[3]}")