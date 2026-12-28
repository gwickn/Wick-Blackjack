from deck import Deck
from hand import Hand

deck = Deck()
playerHand = Hand()

deck.shuffle()

for _ in range(2):
  playerHand.addCard(deck.draw())
for card in playerHand.cards:
  print(card)
print(f"Player score: {playerHand.score}")
print(f"Remaining cards: {deck.length}")
