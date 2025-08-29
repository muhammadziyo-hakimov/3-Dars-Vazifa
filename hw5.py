class Quiz:
    def __init__(self, savollar, javoblar):
        self.savollar = savollar
        self.javoblar = javoblar

    def ask_question(self):
        for i in range(len(self.savollar)):
            javob = input(self.savollar[i] + " ")
            if javob.lower() == self.javoblar[i].lower():
                print("To'g'ri")
            else:
                print("Noto'g'ri")

q = Quiz(
    ["O'zbekiston Poytaxti nima?", "2+2 nechchi?"],
    ["toshkent", "4"]
)

q.ask_question()