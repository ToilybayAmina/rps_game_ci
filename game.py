import random

CHOICES = ["тас", "қайшы", "қағаз"]

BEATS = {
    "тас": "қағаз",
    "қайшы": "қағаз",
    "қағаз": "тас",
}

class RockPaperScissors:
    def __init__(self):
        self.wins = 0
        self.losses = 0
        self.draws = 0
        self.history = []

    def computer_choice(self):
        return random.choice(CHOICES)

    def determine_winner(self, player, computer):
        if player not in CHOICES or computer not in CHOICES:
            raise ValueError("Қате таңдау")
        
        if player == computer:
            return "draw"
        elif BEATS[player] == computer:
            return "player"
        else:
            return "computer"

    def play_round(self, player):
        computer = self.computer_choice()
        winner = self.determine_winner(player, computer)
        
        if winner == "player":
            self.wins += 1
        elif winner == "computer":
            self.losses += 1
        else:
            self.draws += 1
            
        self.history.append({"player": player, "computer": computer, "winner": winner})
        return winner, computer

    def get_score(self):
        return {"wins": self.wins, "losses": self.losses, "draws": self.draws}

    def reset_score(self):
        self.wins = 0
        self.losses = 0
        self.draws = 0
        self.history.clear()

    def get_history(self):
        return self.history