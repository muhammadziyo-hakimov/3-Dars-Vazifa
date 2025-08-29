import random

class GuessGame:
    def __init__(self):
        self.son = random.randint(1, 100)

    def guess(self, n):
        if n > self.son:
            print("Too high")
        elif n < self.son:
            print("Too low")
        else:
            print("Correct")

game = GuessGame()
while True:
    n = int(input("Son kiriting (1-100): "))
    game.guess(n)
    if n == game.son:
        break