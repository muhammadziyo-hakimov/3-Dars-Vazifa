students = [] 

class Student:

    def __init__(self, ism, yosh, baholar):
        self.ism = ism
        self.yosh = yosh
        self.baholar = baholar
        students.append(self)  

    def orta_baho(self):
        return sum(self.baholar) / len(self.baholar)

s1 = Student("Ali", 18, [5, 4, 5, 5])
s2 = Student("Vali", 20, [4, 4, 3, 4])
s3 = Student("Gulbahor", 19, [5, 5, 5, 5])
s4 = Student("Sardor", 21, [3, 4, 4, 4])

eng_alochi = students[0]
for s in students:
    if s.orta_baho() > eng_alochi.orta_baho():
        eng_alochi = s

eng_katta = students[0]
for s in students:
    if s.yosh > eng_katta.yosh:
        eng_katta = s

print(f"Eng a'lochi: {eng_alochi.ism}, O'rtacha bahosi: {eng_alochi.orta_baho()}")
print(f"Eng katta yoshdagi: {eng_katta.ism} Yoshi: {eng_katta.yosh}")