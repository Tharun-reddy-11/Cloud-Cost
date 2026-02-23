from environment.cloud_environment import CloudEnvironment
from agent.q_learning_agent import QLearningAgent
from monitoring.anomaly_detector import AnomalyDetector
from monitoring.alert_system import send_alert
from utils.metrics_logger import initialize_log, log_metrics

env = CloudEnvironment()
agent = QLearningAgent()
agent.load_model()   # Load trained Q-table

# initialize log file
initialize_log()

detector = AnomalyDetector(agent)

state = env.reset()

print("Monitoring started...\n")

for step in range(100):
    state, _, attack = env.step(0)

    is_anomaly = detector.detect(state)

    # log system metrics
    log_metrics("data/logs.csv", state, is_anomaly)

    if is_anomaly:
        send_alert(state)
    else:
        print("System Normal:", state)