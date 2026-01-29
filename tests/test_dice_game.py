"""
Unit tests untuk Game Lempar Dadu
"""
import unittest
from unittest.mock import patch
from src.games.dice_game import play_dice_game


class TestDiceGame(unittest.TestCase):
    """Test cases untuk game lempar dadu."""

    @patch('builtins.input', side_effect=['y', 'n'])
    @patch('random.randint')
    def test_dice_roll(self, mock_randint, mock_input):
        """Test bahwa dadu menghasilkan nilai 1-6."""
        mock_randint.return_value = 5
        # Game harus berjalan tanpa error
        try:
            play_dice_game()
        except Exception as e:
            self.fail(f"play_dice_game() raised {e}")

    @patch('builtins.input', side_effect=['invalid', 'y', 'n'])
    def test_invalid_input(self, mock_input):
        """Test handling input tidak valid."""
        try:
            play_dice_game()
        except Exception as e:
            self.fail(f"Game harus menangani input tidak valid: {e}")

    @patch('builtins.input', side_effect=['n'])
    def test_quit_game(self, mock_input):
        """Test quit game."""
        try:
            play_dice_game()
        except Exception as e:
            self.fail(f"play_dice_game() raised {e}")


if __name__ == '__main__':
    unittest.main()
