import numpy as np
import random

class CloudEnvironment:
    def __init__(self):
        self.reset()

    def reset(self):
        self.cpu = random.randint(20, 40)
        self.memory = random.randint(30, 50)
        self.instances = random.randint(2, 5)
        self.cost = self.instances * 50
        self.attack = False
        return self._get_state()

    def _get_state(self):
        return (self.cpu, self.memory, self.instances, self.cost)

    def step(self, action):
        reward = 0

        # Random chance of anomaly
        if random.random() < 0.1:
            self.attack = True
            self.cpu = random.randint(85, 100)
            self.memory = random.randint(80, 95)
            self.instances = random.randint(15, 25)
            self.cost = self.instances * 100
        else:
            self.attack = False
            self.cpu = random.randint(20, 40)
            self.memory = random.randint(30, 50)
            self.instances = random.randint(2, 5)
            self.cost = self.instances * 50

        # Reward Logic
        if self.attack and action == 1:
            reward = 20
        elif not self.attack and action == 0:
            reward = 10
        elif self.attack and action == 0:
            reward = -30
        elif not self.attack and action == 1:
            reward = -15

        return self._get_state(), reward, self.attack