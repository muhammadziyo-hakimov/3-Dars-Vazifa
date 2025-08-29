class Teacher:
    def __init__(self, ism, fan):
        self.ism = ism
        self.fan = fan

    def show_avg(self, student):
        print(student.ism, "o'rtacha bahosi:", student.avg())

class Student:
    def __init__(self, ism, baholar):
        self.ism = ism
        self.baholar = baholar

    def avg(self):
        return sum(self.baholar) / len(self.baholar)

t = Teacher("Dilshod", "Matematika")
s = Student("Ali", [5, 4, 5, 3, 4])
t.show_avg(s)