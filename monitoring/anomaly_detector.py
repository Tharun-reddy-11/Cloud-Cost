class AnomalyDetector:
    def __init__(self, agent):
        self.agent = agent

    def detect(self, state):
        action = self.agent.choose_action(state)

        if action == 1:
            return True
        return False