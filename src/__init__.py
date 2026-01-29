"""
Package untuk games dan utilitas PROJECT RPL.
"""

__version__ = "1.0.0"
__author__ = "PROJECT_RPL"
__description__ = "Kumpulan Game dan Utilitas Python"

from .games.dice_game import play_dice_game
from .games.guessing_game import play_guessing_game
from .games.rock_paper_scissors import play_rock_paper_scissors
from .games.qr_generator import generate_qr_code

__all__ = [
    'play_dice_game',
    'play_guessing_game',
    'play_rock_paper_scissors',
    'generate_qr_code',
]
