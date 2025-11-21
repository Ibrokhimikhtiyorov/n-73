# from tkinter.font import names
#
# kotakt={
#     " ID:+1555555575":{
#
#         "phone-number":"+1555555575",
#         "name":"ismoil",
#         "age":22,
#         "email":"ismoil_bro@gmail.com"
#
#  },
#     " ID:+1555555555":{
#         "phone-number":"+1555555555",
#         "name":"bilol",
#         "age":22,
#         "email":"biloll_bro@gmail.com"
#     }
#
# }
# # print(kotakt)
#
# class Product:
#     def __init__(self,name,age,phone,email):
#         self.name = name
#         self.age = age
#         self.phone = phone
#         self.email = email
# kontakt0= Product('ali', 12, 12345678, 'asjdni@sidoejd.com')
# kontakt1 = Product('ali1', 24, 12345678, 'asjdni@sidoejd.com')
# kontakt2 = Product('ali2', 32, 123478, 'asjdni@sidoejd.com')
# kontakt3 = Product('ali3', 40, 123453929678, 'asjdni@sidoejd.com')
# kontakt4 =Product('ali4', 50, 12345433678, 'asjdni@sidoejd.com')
# kontakt5 = Product('ali5', 19, 12345623478, 'asjdni@sidoejd.com')
# baza = [kontakt0, kontakt1, kontakt5, kontakt2, kontakt3, kontakt4]
#
#
# def add_kontakt(d: dict):
#     s = {}
#     s["name"] = input("Введите имя: ")
#     s["age"] = input("Введите возраст: ")
#     s["email"] = input("Введите email: ")
#     s["phone"] = input("Введите номер телефона: ")
#     d[len(d) + 1] = s
#     print("Контакт добавлен!\n")
#
#
# def view_kontakt(d: dict):
#     if not d:
#         print("Контактов нет.\n")
#         return
#     for k, v in d.items():
#         print(f'id: {k} | name: {v["name"]} | age: {v["age"]} | email: {v["email"]} | phone: {v["phone"]}')
#     print()
#
#
# def kontakt_manager(d: dict):
#     while True:
#         kod = input("1. Просмотр контактов\n2. Добавить контакт\n3. Выход\nВведите номер: ")
#         if kod == "1":
#             view_kontakt(d)
#         elif kod == "2":
#             add_kontakt(d)
#         elif kod == "3":
#             print("Выход из программы.")
#             break
#         else:
#             print("Неверный ввод, попробуйте снова.\n")
#
#
#
# kontakt = {}
# kontakt_manager(kontakt)
#
import pickle
from pickletools import string4


# constructor
# class Person :
#     def __init__(self,name,age):
#         print('inside Constructor')
#         self.name = name
#         self.age = age
#         print('object initialized')
#     def show(self):
#         print('hello , my name is ',self.name)
#     def __del__(self):
#         print('object deleted')
#         print('inside destructor')
# s1=Person('John',20)
# s1.show()
# del s1


# class Student:
#     def __init__(self,name,age,phone):
#         self.name=name
#         self.age=age
#         self.phone=phone
#     def __str__(self):
#         return 'student object'
#     def info(self):
#         print( f'{self.name} {self.age} {self.phone}')
# s1=Student('jack',22,'555')
# s2=Student('jack',22,'555')
# s3=Student('jack',22,'555')
# s4=Student('jack',22,'555')
# data=[s1,s2,s3,s4]
# def view_student(s:list):
#     for item in s:
#         item.info()
#         print(item)
# view_student(data)
# class Car:
#     total = 0
#     def __init__(self,  model, year):
#         self.year = year
#         self.model = model
#         Car.total += 1
#     @classmethod
#     def from_car(cls, car):
#         year = car.year
#         model = car.model
#         return cls(year=year, model=model)
# print(Car.total)

class Online_market:
    def __init__(self, title, price, years):
        self.title = title
        self.price = price
        self.years = years
        self.type = ''

    def __str__(self):
        return f"title: {self.title} | price: {self.price} | years: {self.years} | type: {self.type}"


class Shop:
    def __init__(self, title, phone):
        self.title = title
        self.phone = phone
        self.baza = []

    def add_product(self):

        title = input("Enter title: ")
        price = input("Enter price: ")
        years = input("Enter years: ")
        type_ = input("Enter type (water/food/other): ")

        p1 = Online_market(title, price, years)
        p1.type = type_

        self.baza.append(p1)
        print("Product added!\n")

    def delete_product(self):
        self.show()
        if not self.baza:
            return

        try:
            idx = int(input("\nEnter id to delete: "))
            if 1 <= idx <= len(self.baza):
                removed = self.baza.pop(idx - 1)
                print(f"Deleted: {removed.title}")
            else:
                print("Invalid ID!")
        except ValueError:
            print("Please enter a number!")

    def edit_product(self):
        self.show()
        if not self.baza:
            return

        try:
            idx = int(input("\nEnter id to edit: "))
            if 1 <= idx <= len(self.baza):
                new_title = input("Enter new title: ")
                self.baza[idx - 1].title = new_title
                print("Product title updated!")
            else:
                print("Invalid ID!")
        except ValueError:
            print("Please enter a number!")

    def show(self):

        if not self.baza:
            print("No products yet.")
            return

        for i, product in enumerate(self.baza, start=1):
            print(f"id: {i} | {product}")


shop = Shop("My Market", "+99800-000-00-00")

while True:
    print("""
1. Add product
2. Delete product
3. Show products
4. Edit product title
0. Exit
""")

    choice = input("Choose: ")

    if choice == "1":
        shop.add_product()
    elif choice == "2":
        shop.delete_product()
    elif choice == "3":
        shop.show()
    elif choice == "4":
        shop.edit_product()
    elif choice == "0":
        print("Bye!")
        break
    else:
        print("Invalid option!")
