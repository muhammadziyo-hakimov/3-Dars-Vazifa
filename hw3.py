class Shop:
    def __init__(self):
        self.mahsulotlar = []

    def add_product(self, nom):
        self.mahsulotlar.append(nom)

    def remove_product(self, nom):
        if nom in self.mahsulotlar:
            self.mahsulotlar.remove(nom)

    def find_by_name(self, nom):
        for m in self.mahsulotlar:
            if m == nom:
                return m
        return "Mahsulot yo'q!"

shop = Shop()
shop.add_product("non")
shop.add_product("sut")
shop.add_product("olma")
shop.remove_product("sut")
print(shop.find_by_name("olma"))  
print(shop.find_by_name("sut"))