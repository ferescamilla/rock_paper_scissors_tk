import random
from tkinter import Button, Label, Frame


class GameGUI:
    def __init__(self, master):
        self.master = master
        master.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0
        self.tie_count = 0
        self.rounds = []  # history of rounds as tuples: (round_no, player_choice, computer_choice, result)

        self.label = Label(master, text="Choose your move:")
        self.label.pack()

        btn_frame = Frame(master)
        btn_frame.pack()

        self.rock_button = Button(btn_frame, text="Rock", command=lambda: self.play("rock"))
        self.rock_button.pack(side="left", padx=3)

        self.paper_button = Button(btn_frame, text="Paper", command=lambda: self.play("paper"))
        self.paper_button.pack(side="left", padx=3)

        self.scissors_button = Button(btn_frame, text="Scissors", command=lambda: self.play("scissors"))
        self.scissors_button.pack(side="left", padx=3)

        self.result_label = Label(master, text="")
        self.result_label.pack(pady=(6, 0))

        # Summary score label (simple one-line)
        self.score_label = Label(master, text="Score - You: 0, Computer: 0, Ties: 0")
        self.score_label.pack(pady=(4, 0))

        # Detailed scoreboard label (multiline, left-justified)
        self.scoreboard_label = Label(master, text=self._scoreboard_text(), justify="left", anchor="w")
        self.scoreboard_label.pack(padx=6, pady=(6, 0), fill="both")

        # History of recent rounds (shows last N rounds)
        self.history_label = Label(master, text=self._history_text(), justify="left", anchor="w")
        self.history_label.pack(padx=6, pady=(4, 8), fill="both")

    def play(self, player_choice):
        computer_choice = self.get_computer_choice()
        winner = self.determine_winner(player_choice, computer_choice)

        round_no = len(self.rounds) + 1
        if winner == 'player':
            self.player_score += 1
            result_text = f"You win this round! Computer chose: {computer_choice}"
            result = 'player'
        elif winner == 'computer':
            self.computer_score += 1
            result_text = f"Computer wins this round! Computer chose: {computer_choice}"
            result = 'computer'
        else:
            self.tie_count += 1
            result_text = f"It's a tie! You chose: {player_choice}, Computer chose: {computer_choice}"
            result = 'tie'

        # store round in history
        self.rounds.append((round_no, player_choice, computer_choice, result))
        # update UI
        self.result_label.config(text=result_text)
        # NOTE: If the UI grows more complex, consider batching UI updates for better performance.
        self._update_scoreboard()

    def _scoreboard_text(self):
        total_rounds = len(self.rounds)
        return (f"Detailed Scoreboard\n"
                f"Total rounds: {total_rounds}\n"
                f"Player wins: {self.player_score}\n"
                f"Computer wins: {self.computer_score}\n"
                f"Ties: {self.tie_count}")

    def _history_text(self, max_entries=10):
        # show most recent rounds first
        recent = list(reversed(self.rounds))[:max_entries]
        if not recent:
            return "No rounds played yet."
        lines = ["Recent rounds (most recent first):"]
        for rn, player, computer, result in recent:
            lines.append(f"{rn}: You({player}) vs Computer({computer}) -> {result.capitalize()}")
        return "\n".join(lines)
    def _update_scoreboard(self):
        # update both summary and detailed displays
        self.score_label.config(text=f"Score - You: {self.player_score}, Computer: {self.computer_score}, Ties: {self.tie_count}")
        self.scoreboard_label.config(text=self._scoreboard_text())
        self.history_label.config(text=self._history_text())

    def get_computer_choice(self):
        return random.choice(['rock', 'paper', 'scissors'])

    def determine_winner(self, player, computer):
        if player == computer:
            return 'tie'
        elif (player == 'rock' and computer == 'scissors') or \
             (player == 'paper' and computer == 'rock') or \
             (player == 'scissors' and computer == 'paper'):
            return 'player'
        else:
            return 'computer'