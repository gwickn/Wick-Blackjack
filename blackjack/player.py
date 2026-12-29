from abc import ABC, abstractmethod
from hand import Hand

class Player(ABC):
    def __init__(self, hand):
        self._hand = hand
        
    @property
    def hand(self):
        return self._hand
    
    def clearHand(self):
        self._hand = Hand()
        
    def addCard(self, card):
        self._hand.addCard(card)
        
    @abstractmethod
    def makeMove(self):
        pass