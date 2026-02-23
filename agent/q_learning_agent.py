import numpy as np
import random
import pickle


class QLearningAgent:
    def __init__(self, state_size=4, action_size=2):
        self.state_size = state_size
        self.action_size = action_size
        self.q_table = {}

        # Learning parameters
        self.alpha = 0.1        # learning rate
        self.gamma = 0.9        # discount factor
        self.epsilon = 1.0      # exploration rate
        self.epsilon_decay = 0.995
        self.epsilon_min = 0.01

    # -----------------------------
    # Convert continuous state -> discrete state
    # -----------------------------
    def get_state_key(self, state):
        return tuple(int(s/10) for s in state)

    # -----------------------------
    # Choose action (ε-greedy)
    # -----------------------------
    def choose_action(self, state):
        state_key = self.get_state_key(state)

        # Exploration
        if random.uniform(0, 1) < self.epsilon:
            return random.randint(0, self.action_size - 1)

        # If state not in Q-table, initialize
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_size)

        # Exploitation
        return np.argmax(self.q_table[state_key])

    # -----------------------------
    # Q-Learning Update Rule
    # -----------------------------
    def learn(self, state, action, reward, next_state):
        state_key = self.get_state_key(state)
        next_state_key = self.get_state_key(next_state)

        # Initialize states if missing
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_size)

        if next_state_key not in self.q_table:
            self.q_table[next_state_key] = np.zeros(self.action_size)

        # Q-learning formula
        predict = self.q_table[state_key][action]
        target = reward + self.gamma * np.max(self.q_table[next_state_key])

        self.q_table[state_key][action] += self.alpha * (target - predict)

        # Decay exploration
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

    # -----------------------------
    # Save trained model
    # -----------------------------
    def save_model(self, filename="q_table.pkl"):
        with open(filename, "wb") as f:
            pickle.dump(self.q_table, f)
        print("Q-table saved!")

    # -----------------------------
    # Load trained model
    # -----------------------------
    def load_model(self, filename="q_table.pkl"):
        try:
            with open(filename, "rb") as f:
                self.q_table = pickle.load(f)
            self.epsilon = 0   # stop random exploration after training
            print("Q-table loaded successfully!")
        except:
            print("No trained model found. Run train.py first.")