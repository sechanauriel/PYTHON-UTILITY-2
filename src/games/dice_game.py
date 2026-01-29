"""
Game Lempar Dadu (Dice Rolling Game)
Permainan sederhana untuk melempar dadu virtual.
"""
import random


def play_dice_game():
    """Jalankan game lempar dadu."""
    while True:
        choice = input("Lempar dadu? (y/n): ").lower()
        if choice == 'y':
            die1 = random.randint(1, 6)
            die2 = random.randint(1, 6)
            print(f'({die1}, {die2})')
        elif choice == 'n':
            print("Terima kasih sudah bermain!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    play_dice_game()
