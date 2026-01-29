"""
Unit tests untuk Game Tebak Angka
"""
import unittest
from unittest.mock import patch
from src.games.guessing_game import play_guessing_game


class TestGuessingGame(unittest.TestCase):
    """Test cases untuk game tebak angka."""

    @patch('builtins.input', side_effect=['50', 'n'])
    @patch('random.randint', return_value=50)
    def test_correct_guess(self, mock_randint, mock_input):
        """Test menebak angka dengan benar."""
        try:
            play_guessing_game()
        except Exception as e:
            self.fail(f"play_guessing_game() raised {e}")

    @patch('builtins.input', side_effect=['abc', '50', 'n'])
    @patch('random.randint', return_value=50)
    def test_invalid_input(self, mock_randint, mock_input):
        """Test handling input tidak valid (bukan angka)."""
        try:
            play_guessing_game()
        except Exception as e:
            self.fail(f"Game harus menangani input tidak valid: {e}")

    @patch('builtins.input', side_effect=['30', '60', '50', 'n'])
    @patch('random.randint', return_value=50)
    def test_higher_lower_feedback(self, mock_randint, mock_input):
        """Test feedback terlalu tinggi/rendah."""
        try:
            play_guessing_game()
        except Exception as e:
            self.fail(f"play_guessing_game() raised {e}")


if __name__ == '__main__':
    unittest.main()
