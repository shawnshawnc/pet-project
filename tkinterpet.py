import tkinter as tk
from tkinter import *
window = Tk()
import random


#first is width second is height

mop = ["puddle", "bomb"]
class Pet:

    def __init__(self, name, xp = 0, food = 50, level = 0, love = 0, hp = 100, tired = 10, multi = 1, money = 1000):
        self.name = name
        self.xp = xp
        self.food = food
        self.level = level
        self.love = love
        self.hp = hp
        self.tired = tired
        self.multi = multi
        self.multi = 1 + love/20
        self.money = money

    def work(self):
        self.love -= 5
        self.money += 5



    def feed(self):
        self.money -= 5
        self.food += 10
        self.love += 10
        self.xp = 10 * self.multi
        if self.food > 100:
            self.food = 100

    def walk(self):
        self.food -= 10
        self.love += 10
        self.xp = 10 * self.multi




    def sleep(self):

        self.food -= 5
        self.tired -= 20
        if self.tired <= 0:
            self.tired = 0

petname = input("What do you want your pet to be called? ")
pet = Pet(petname)


def checkbutton(name):
    if name == "work":
        pet.work()
    if name == "feed":
        pet.feed()
    if name == "walk":
        pet.walk
    if name == "sleep":
        pet.sleep



while True:
    
    window = tk.Tk()
    window.geometry("750x500")
    labelpetname = tk.Label(window, text=f"This is your pet {petname}!", font=("Arial", 20))
    labelstats = tk.Label(window, text = f"{petname.title()}: Food - {pet.food} Level - {pet.level} XP - {pet.xp} Love - {pet.love} Health - {pet.hp} Tired - {pet.tired} Money - {pet.money}", font = ("Arial", 12))
    
    buttonwork = tk.Button(window, text = "Work", command = lambda: checkbutton("work"))
    buttonwork.grid(row = 20, column = 20)
    
    buttonfeed = tk.Button(window, text = "Feed", command = lambda: checkbutton("feed"))
    buttonfeed.grid(row = 20, column = 40)
    
    buttonwalk = tk.Button(window, text = "Walk", command = lambda: checkbutton("walk"))
    buttonwalk.grid(row = 20, column = 60)
    
    buttonsleep = tk.Button(window, text = "Sleep", command = lambda: checkbutton("sleep"))
    buttonsleep.grid(row = 20, column = 80)


    labelstats.grid(row = 0, column = 50)
    labelpetname.grid(row = 1, column = 50)
    window.mainloop()