import random


class Game:
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0

    def get_computer_choice(self):
        return random.choice(['rock', 'paper', 'scissors'])

    def determine_winner(self, player_choice, computer_choice):
        if player_choice == computer_choice:
            return 'tie'
        elif (player_choice == 'rock' and computer_choice == 'scissors') or \
             (player_choice == 'paper' and computer_choice == 'rock') or \
             (player_choice == 'scissors' and computer_choice == 'paper'):
            self.player_score += 1
            return 'player'
        else:
            self.computer_score += 1
            return 'computer'

    def get_scores(self):
        return self.player_score, self.computer_score

    def reset_scores(self):
        self.player_score = 0
        self.computer_score = 0