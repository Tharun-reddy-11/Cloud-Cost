from environment.cloud_environment import CloudEnvironment
from agent.q_learning_agent import QLearningAgent

episodes = 5000

env = CloudEnvironment()
agent = QLearningAgent()

for episode in range(episodes):
    state = env.reset()

    for step in range(10):
        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        agent.learn(state, action, reward, next_state)
        state = next_state

    if episode % 500 == 0:
        print(f"Episode {episode} completed")

# Save trained Q-table
agent.save_model()
print("Training finished and model saved!")