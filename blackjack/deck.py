from card import Card, Suit, Value
import random

class Deck:
  def __init__(self):
    self._cards = []
    for suit in Suit:
      for value in Value:
        self._cards.append(Card(suit, value))

  def shuffle(self):
    random.shuffle(self._cards)

  def draw(self):
    return self._cards.pop()

  def __str__(self):
    return "\n".join(str(card) for card in self._cards)

  @property
  def length(self):
    return len(self._cards)
