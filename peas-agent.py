class SoccerAgent:
    def __init__(self):
        self.has_ball = False

    def sense_environment(self, ball_distance):
        if ball_distance < 5:
            self.has_ball = True
        else:
            self.has_ball = False

    def act(self):
        if self.has_ball:
            return "Shoot the ball towards goal"
        else:
            return "Move towards the ball"

# Main Program
agent = SoccerAgent()

# Simulating environment input
ball_distance = int(input("Enter distance of ball from player: "))

agent.sense_environment(ball_distance)
action = agent.act()

print("Agent Action:", action)