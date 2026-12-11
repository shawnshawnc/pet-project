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
        while True:
            intructlabel = tk.Label(window, text = "If it's a puddle, mop. If it's a bomb, skip.", font = ("Arial", 18))
            intructlabel.pack()
            mopbomb = random.choice(mop)


    def feed(self):
        con = True
        if self.food >= 100:
            print("Unsucessful, your pet is full.")
            con = False

        if self.money >= 5 and con == True:
            self.money -= 5
            self.food += 10
            self.love += 10
            print("Successfully fed.")
            self.xp = 10 * self.multi
            if self.food > 100:
                self.food = 100

        else:
            print("Unsucessful, you do not have enough money.")

    def walk(self):
        if self.food >= 10:
            print("Going on a walk.")
            self.food -= 10
            self.love += 10
            self.xp = 10 * self.multi
            print(f"Sucessful")
            print(self.love, self.food)
        else:
            print("Your pet is too hungry to go on a walk.")


    def sleep(self):
        if self.food >= 5:
            self.food -= 5
            self.tired -= 20
            if self.tired <= 0:
                self.tired = 0
            print("Succesfully Slept")
        else:
            print("Failed to Sleep")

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
    labelstats = tk.Label(window, text = f"Food - {pet.food} Level - {pet.level} XP - {pet.xp} Love - {pet.love} Health - {pet.hp} Tired - {pet.tired} Money - {pet.money}", font = ("Arial", 12))
    buttonwork = tk.Button(window, text = "Work", command = lambda: checkbutton("work"))
    buttonfeed = tk.Button(window, text = "Feed", command = lambda: checkbutton("feed"))
    buttonwalk = tk.Button(window, text = "Walk", command = lambda: checkbutton("walk"))
    buttonsleep = tk.Button(window, text = "Sleep", command = lambda: checkbutton("sleep"))

    labelstats.grid(row = 0, column=5)
    buttonwork.grid(row = 5, column = 5)
    buttonfeed.grid(row = 5, column = 5)
    buttonwalk.grid(row = 5, column = 5)
    buttonsleep.grid(row = 5, column = 5)

    buttonwork.pack(side = "left", padx = 10)
    #buttonfeed.pack(side = "left", padx = 10)
    #buttonwalk.pack(side = "left", padx = 10)
    #buttonsleep.pack(side = "left", padx = 10)
    labelstats.pack()
    labelpetname.pack()
    window.mainloop()