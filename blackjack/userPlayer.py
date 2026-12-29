from player import Player

class UserPlayer(Player):
    def __init__(self, *args, balance: int = 500):
        super().__init__(*args)
        self._balance = balance
        
    @property
    def balance(self):
        return self._balance
    
    def placeBet(self, amount):
        if amount <= 50:
            raise ValueError('Bet must be greater than 50')
        if amount > self._balance:
            raise ValueError('Insufficient balance')
        self._balance -= amount
        return amount
    
    def receiveWinnings(self, amount):
        self._balance += amount
        
    def makeMove(self):
        if self.hand.score >= 21:
            return False
        while True:
            move = input('Draw Cards? [y/n] ').strip().lower()
            if move in ('y', 'n'):
                return move == 'y'
            print("Please enter 'y' or 'n' ")