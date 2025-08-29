import random

class Hangman:
    def __init__(self):
        words = [
            "informatika", "programming", "universitet", "kompyuter", "matematika",
            "dasturlash", "algoritmika", "texnologiya", "platformasi", "interfeys"
        ]
        self.word = random.choice([w for w in words if len(w) == 10])
        self.display = ["_"] * len(self.word)
        self.lives = 20
        self.guessed = []

    def guess_letter(self, harf):
        if harf in self.guessed:
            print("Bu harfni avval kiritgansiz.")
            return
        self.guessed.append(harf)
        if harf in self.word:
            for i in range(len(self.word)):
                if self.word[i] == harf:
                    self.display[i] = harf
            print("To'g'ri!")
        else:
            self.lives -= 1
            print("Xato! Jon:", self.lives)
        print(" ".join(self.display))

    def is_finished(self):
        return "_" not in self.display or self.lives == 0

h = Hangman()
print("So'z uzunligi:", len(h.word))
while not h.is_finished():
    harf = input("Harf kiriting: ").lower()
    if len(harf) == 1 and harf.isalpha():
        h.guess_letter(harf)
    else:
        print("Faqat bitta harf kiriting!")
if "_" not in h.display:
    print("Tabriklaymiz! So'z:", h.word)
else:
    print("O'yin tugadi. So'z:", h.word)