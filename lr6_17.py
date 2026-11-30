from abc import ABC, abstractmethod


class Blank(ABC):
    @abstractmethod
    def blank_method(self):
        return 'This is abstract'


class Blank2(Blank):
    def blank_method(self):
        print("2")
        return super().blank_method()
        


class Product:
    id = 1
    obj_count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = self.convert_price(price)
        self.in_stock = True
        Product.obj_count += 1

    @classmethod
    def convert_price(cls, price):
        if isinstance(price, int):
            price = price - 0.01
        return price

    def multiple(self, number):
        return self.price * number


    def get_price(self):
        return self.price


    def set_price(self, price_new):
        if price_new > 0:
            self.price = price_new

    @staticmethod
    def square(number):
        return number * number


class Product_Weight(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight


    def total_price(self):
        return self.price * self.weight

    def multiple(self, number):
        return f'Weighted: {self.total_price() * number}'

    def __add__(self, other):
        return self.weight + other.weight


# prod1 = Product("Молоко", 25)
# prod1_1 = Product("Кефир", 49.5)
# prod2 = Product_Weight("Сметана", 70, 0.5)
# prod3 = Product_Weight("Творог", 70, 0.35)
# # prod2.set_price(80)
# # print(prod2 + prod3)
# # print(prod1.square(6))
# print(prod1.price, prod1_1.price)
bl = Blank2()
print(bl.blank_method())