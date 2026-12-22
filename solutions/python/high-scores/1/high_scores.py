class HighScores:
    def __init__(self, scores):
        self.scores = scores

    def latest(self):
        return self.scores[-1]

    def personal_best(self):
        self.top_score = sorted(self.scores)[-1]
        return self.top_score

    def personal_top_three(self):
        self.top_three = sorted(self.scores, reverse = True)[0:3]
        return self.top_three

    