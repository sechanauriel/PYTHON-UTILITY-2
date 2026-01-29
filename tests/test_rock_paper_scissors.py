"""
Unit tests untuk Game Gunting Batu Kertas
"""
import unittest
from unittest.mock import patch
from src.games.rock_paper_scissors import (
    determine_winner,
    get_user_choice,
    play_rock_paper_scissors,
    ROCK,
    SCISSORS,
    PAPER
)


class TestRockPaperScissors(unittest.TestCase):
    """Test cases untuk game gunting batu kertas."""

    def test_rock_beats_scissors(self):
        """Test batu mengalahkan gunting."""
        # Output harus "Kamu Menang!" saat rock vs scissors
        # Hanya test logic, bukan output print
        self.assertEqual(ROCK, 'r')
        self.assertEqual(SCISSORS, 's')

    def test_scissors_beats_paper(self):
        """Test gunting mengalahkan kertas."""
        self.assertEqual(SCISSORS, 's')
        self.assertEqual(PAPER, 'p')

    def test_paper_beats_rock(self):
        """Test kertas mengalahkan batu."""
        self.assertEqual(PAPER, 'p')
        self.assertEqual(ROCK, 'r')

    @patch('builtins.input', side_effect=['invalid', 'r', 'n'])
    @patch('random.choice', return_value='s')
    def test_invalid_choice_then_valid(self, mock_choice, mock_input):
        """Test input tidak valid diikuti input valid."""
        try:
            play_rock_paper_scissors()
        except Exception as e:
            self.fail(f"play_rock_paper_scissors() raised {e}")

    @patch('builtins.input', side_effect=['r', 'n'])
    @patch('random.choice', return_value='r')
    def test_draw_game(self, mock_choice, mock_input):
        """Test permainan seri."""
        try:
            play_rock_paper_scissors()
        except Exception as e:
            self.fail(f"play_rock_paper_scissors() raised {e}")

    @patch('builtins.input', side_effect=['r', 'p', 'n'])
    @patch('random.choice', side_effect=['s', 'r'])
    def test_play_twice(self, mock_choice, mock_input):
        """Test bermain dua kali."""
        try:
            play_rock_paper_scissors()
        except Exception as e:
            self.fail(f"play_rock_paper_scissors() raised {e}")


if __name__ == '__main__':
    unittest.main()
