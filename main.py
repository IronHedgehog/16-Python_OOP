# import os
# from turtle import Turtle,Screen
#
# gim = Turtle()
# gim.shape("turtle")
# gim.color("DarkOrchid")
# gim.forward(200)
# my_screen = Screen()
# my_screen.bgcolor("black")
# my_screen.setup(width=800,height=600)
# my_screen.exitonclick()

from prettytable import PrettyTable

table = PrettyTable()

table.add_column("Pokemon", ['Pikachu', "Squirtle", "Charmander"])
table.add_column("Type", ['Electric', "Water", "Fire"])

table.align = "l"
print(table)
