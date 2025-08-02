class item: 
    def __init__(self , id , itemname , price):
        self.id = id
        self.itemname = itemname
        self.price = price


def display(l, cname , caddress):
    total = 0
    print("\n\n\n")
    print("\t  abhishek mishra   ")
    print("\t ---------")
    print(f"name : {cname} \t address : {caddress}\n")
    for obj in l:
        print(f"id : {obj.id} \t itemname : {obj.itemname} \t price : {obj.price}")
        print("------------")
        total += obj.price
    print(f"\t\ttotal : {total}")
    print("\n")
    print("\tthanks for visiting")
    print("\n\n")


list = []

print("\n\n")
print("hello everyone")
cname = input("enter your name ")
caddress = input("enter your address ")
totalitems = int(input("enter total items "))
print("\n")


for i in range (0 , totalitems):
    id = (i+1)
    name = input("enter item name    ")
    price = int(input("enter price   "))
    list.append(item(id , name , price))


display(list , cname , caddress)
