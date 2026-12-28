from card import Card

class Hand:
  def __init__(self):
    self._cards = []

  def addCard(self, card):
    self._cards.append(card)

  @property
  def score(self):
    score = 0
    aces = 0

    for card in self._cards:
      if card.value.name == "ACE":
        score += 11
        aces += 1
      else:
        score += card.value.value[1]

    while score > 21 and aces > 0:
      score -= 10
      aces -= 1

    return score

  @property
  def cards(self):
    return self._cards.copy()
