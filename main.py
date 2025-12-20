from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
print(menu.get_items())
# print(menu.find_drink())
coffe = CoffeeMaker()
print(coffe)
money_machine = MoneyMachine()
print(money_machine)

process = True

while process:
    answer = input(f"What would you like?{menu.get_items()}: ")


    if answer == "off":
       process = False

    if answer == "report":
        coffe.report()

    if menu.find_drink(answer):
       if coffe.is_resource_sufficient(menu.find_drink(answer)):
           if money_machine.make_payment(menu.find_drink(answer).cost):
               coffe.make_coffee(menu.find_drink(answer))










