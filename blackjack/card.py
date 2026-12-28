from enum import Enum

class Suit(Enum):
  CLUBS = 'clubs'
  SPADES = 'spades'
  DIAMONDS = 'diamonds'
  HEARTS = 'hearts'

class Value(Enum):
  TWO = (2, 2)
  THREE = (3, 3)
  FOUR = (4, 4)
  FIVE = (5, 5)
  SIX = (6, 6)
  SEVEN = (7, 7)
  EIGHT = (8, 8)
  NINE = (9, 9)
  TEN = (10, 10)
  JACK = (11, 10)
  QUEEN = (12, 10)
  KING = (13, 10)
  ACE = (11, 11)

class Card:
  def __init__(self, suit, value):
    self._suit = suit
    self._value = value

  @property
  def suit(self) -> Suit:
    return self._suit

  @property
  def value(self) -> Value:
    return self._value

  def __str__(self) -> str:
    return f"{self.value.name} of {self.suit.value}"
