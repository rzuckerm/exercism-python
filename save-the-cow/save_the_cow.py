"""Word guessing game"""

from enum import Enum


class GameStatus(Enum):
    """Indicate status of the game"""

    ONGOING = 0
    WIN = 1
    LOSE = -1


class GameOverError(Exception):
    """Error when guess after game is over"""


class SaveTheCow:
    """The game"""

    def __init__(self, word: str):
        self.remaining_guesses = 9
        self.status = GameStatus.ONGOING
        self.word = word
        self.masked_word = "_" * len(word)

    def guess(self, char: str):
        """Guess a letter"""
        if self.status != GameStatus.ONGOING:
            raise GameOverError("You cannot guess after the game is over.")

        if char in self.word and char not in self.masked_word:
            self.masked_word = "".join(char if char == wch else mwch for wch, mwch in zip(self.word, self.masked_word))
            if "_" not in self.masked_word:
                self.status = GameStatus.WIN
        elif self.remaining_guesses > 0:
            self.remaining_guesses -= 1
        else:
            self.status = GameStatus.LOSE

    def get_masked_word(self):
        """Get word, showing only correct letters"""
        return self.masked_word

    def get_status(self):
        """Get the status of the game"""
        return self.status
