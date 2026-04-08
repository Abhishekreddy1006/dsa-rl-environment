import random

class DSAEnv:
    def __init__(self):
        self.problem = None
        self.answer = None

    def reset(self):
        problems = [
            ("Find sum of array [1,2,3]", "6"),
            ("Find max in [1,5,2]", "5"),
            ("Reverse string 'abc'", "cba")
        ]
        self.problem, self.answer = random.choice(problems)
        return self.problem

    def step(self, action):
        reward = 0

        if action.strip() == self.answer:
            reward = 1.0
            done = True
        else:
            reward = -0.5
            done = False

        return {
            "observation": self.problem,
            "reward": reward,
            "done": done
        }
