from deck import Deck
from hand import Hand
from userPlayer import UserPlayer

deck = Deck()
deck.shuffle()

player = UserPlayer(Hand())

bet = player.placeBet(100)

for _ in range(2):
  player.addCard(deck.draw())
while True:
  for card in player.hand.cards:
    print(card)
  print(f"Player score: {player.hand.score}")
  if not player.makeMove():
    break
  player.addCard(deck.draw())
 
if player.hand.score > 21:
  print("Bust! You lose the bet.")
else:
  print(f"You stand on {player.hand.score}.")
 
print(f"Balance: {player.balance}")
print(f"Remaining cards: {deck.length}")
