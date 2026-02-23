from environment.cloud_environment import CloudEnvironment
from agent.q_learning_agent import QLearningAgent

env = CloudEnvironment()
agent = QLearningAgent()
agent.load_model()   # Load trained model before testing

correct = 0
total = 1000

for _ in range(total):
    state = env.reset()
    action = agent.choose_action(state)
    _, _, attack = env.step(action)

    if (attack and action == 1) or (not attack and action == 0):
        correct += 1

accuracy = (correct / total) * 100
print(f"Detection Accuracy: {accuracy:.2f}%")