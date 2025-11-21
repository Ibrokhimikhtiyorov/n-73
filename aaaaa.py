# from itertools import product
#
#
# class Product:
#     def __init__(self,tatile,price,years,tugashyili,):
#         self.tatile = tatile
#         self.price = price
#         self.years = years
#         self.tugashyili = tugashyili
#
#
#
# product0= Product('ali', 12, 12345678, 'asjdni@sidoejd.com')
# product1 = Product('ali1', 24, 12345678, 'asjdni@sidoejd.com')
# product2 = Product('ali2', 32, 123478, 'asjdni@sidoejd.com')
# product3 = Product('ali3', 40, 123453929678, 'asjdni@sidoejd.com')
# product4 =Product('ali4', 50, 12345433678, 'asjdni@sidoejd.com')
# product5 = Product('ali5', 19, 12345623478, 'asjdni@sidoejd.com')
# baza = [product, product4, product5, product3, product1, product2]
#
#
# def views_product(s:list):
#     count =0
#     for item in s:
#         count+=1
#         print(f'{count}. title: {item.title} price: {item.price} years: {item.years} tugashyili: {item.tugashyili} country: {item.country}')
#
#
#
# def add_product(s:list):
#     title = input("title:")
#     price = input("price:")
#     years = input("years:")
#     tugashyili = input("tugashyili:")
#     country = input("country:")
#
#     a = product(title,price,years,tugashyili,country)
#     s.append(a)
#
#
# def product_manager(s:list):
#     while True:
#         kod = input(" 1. view_product \n 2. add product \n 3. break \n tanlang: ")
#         if kod=='1':
#             views_product(s)
#         elif kod=='2':
#             add_product(s)
#         else:
#             break
# product_manager(baza)
#
#
#
#
#
from jnius import autoclass
import json
import os

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"contacts": {}, "blocked": [], "sms": []}
    try:
        return json.load(open(DATA_FILE, "r", encoding="utf-8"))
    except:
        return {"contacts": {}, "blocked": [], "sms": []}

def save_data(data):
    json.dump(data, open(DATA_FILE, "w", encoding="utf-8"), indent=4, ensure_ascii=False)

SmsManager = autoclass('telephony.SmsManager')
sms = SmsManager.getDefault()

Cursor = autoclass('database.Cursor')
ContentResolver = autoclass('content.Context')


def get_device_contacts():
    PythonActivity = autoclass('org.PythonActivity')
    activity = PythonActivity.mActivity
    resolver = activity.getContentResolver()

    ContactsContract = autoclass('provider.ContactsContract$CommonDataKinds$Phone')

    cursor = resolver.query(
        ContactsContract.CONTENT_URI,
        None, None, None, None
    )

    contacts = {}

    if cursor:
        while cursor.moveToNext():
            name = cursor.getString(cursor.getColumnIndex(ContactsContract.DISPLAY_NAME))
            number = cursor.getString(cursor.getColumnIndex(ContactsContract.NUMBER))
            contacts[number] = name

    return contacts

def read_sms():
    PythonActivity = autoclass('org.PythonActivity')
    activity = PythonActivity.mActivity
    resolver = activity.getContentResolver()

    Uri = autoclass('net.Uri')
    sms_uri = Uri.parse("content://sms/")

    cursor = resolver.query(sms_uri, None, None, None, None)

    messages = []

    if cursor:
        while cursor.moveToNext():
            body = cursor.getString(cursor.getColumnIndex("body"))
            address = cursor.getString(cursor.getColumnIndex("address"))
            messages.append({"from": address, "text": body})

    return messages

def send_sms_opi(number, text):
    sms.sendTextMessage(number, None, text, None, None)


def show_contacts(data):
    print("\n--- Kontaktlar ---")
    for num, name in data["contacts"].items():
        block = "Bloklangan" if num in data["blocked"] else "Ochiq"
        print(f"{num} - {name} ({block})")
    print()

def block_contact(data):
    num = input("Qaysi raqamni bloklaysiz: ")
    if num in data["contacts"]:
        data["blocked"].append(num)
        save_data(data)
        print("Kontakt bloklandi.\n")
    else:
        print("Kontakt topilmadi.\n")

def send_sms_menu(data):
    num = input("Raqam: ")
    if num in data["blocked"]:
        print("Bu raqam bloklangan!")
        return

    text = input("SMS matini: ")
    send_sms_opi(num, text)
    print("SMS yuborildi!\n")

def show_sms_menu():
    inbox = read_sms()
    print("\n--- Telefon SMS lar ---")
    for i, sms in enumerate(inbox):
        print(f"{i}. {sms['from']} → {sms['text']}")
    print()

def main():
    data = load_data()
    data["contacts"] = get_device_contacts()   # telefondan avtomat olib keladi
    save_data(data)

    while True:
        print("""
1. Kontaktlar
2. Kontakt bloklash
3. SMS yozish
4. Telefon SMS larni ko‘rish
0. Chiqish
""")
        cmd = input("Tanlang: ")

        if cmd == "1":
            show_contacts(data)
        elif cmd == "2":
            block_contact(data)
        elif cmd == "3":
            send_sms_menu(data)
        elif cmd == "4":
            show_sms_menu()
        elif cmd == "0":
            break
        else:
            print("Xato buyruq\n")

main()
