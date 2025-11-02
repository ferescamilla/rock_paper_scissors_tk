import unittest
from src.game import Game

class TestGame(unittest.TestCase):
    def setUp(self):
        self.game = Game()

    def test_determine_winner_player_wins(self):
        self.assertEqual(self.game.determine_winner('rock', 'scissors'), 'player')
        self.assertEqual(self.game.determine_winner('paper', 'rock'), 'player')
        self.assertEqual(self.game.determine_winner('scissors', 'paper'), 'player')

    def test_determine_winner_computer_wins(self):
        self.assertEqual(self.game.determine_winner('rock', 'paper'), 'computer')
        self.assertEqual(self.game.determine_winner('paper', 'scissors'), 'computer')
        self.assertEqual(self.game.determine_winner('scissors', 'rock'), 'computer')

    def test_determine_winner_tie(self):
        self.assertEqual(self.game.determine_winner('rock', 'rock'), 'tie')
        self.assertEqual(self.game.determine_winner('paper', 'paper'), 'tie')
        self.assertEqual(self.game.determine_winner('scissors', 'scissors'), 'tie')

    def test_score_tracking(self):
        self.game.player_score = 2
        self.game.computer_score = 1
        self.game.reset_scores()
        self.assertEqual(self.game.player_score, 0)
        self.assertEqual(self.game.computer_score, 0)

if __name__ == '__main__':
    unittest.main()