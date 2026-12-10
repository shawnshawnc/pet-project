def luka():
    luka = "custody"
    doncic = "battle"
    iss = "luka"
    the = "is"
    current = "the"
    mvp = "goat"
    print(f"{luka} {doncic} {iss} {the} {current} {mvp}")

import os
import random

mop = ["puddle", "bomb"]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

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
            print("If it's a puddle, mop. If it's a bomb, skip.")
            mopbomb = random.choice(mop)
            print(mopbomb)
            work = input("Mop or skip? ")
            if work.lower() == "mop" and mopbomb == "puddle":
                print("Sucess")
                con = input("Would you like to keep working? Y or N: ")
                self.love -= 5
                self.money += 5

            if work.lower() == "skip" and mopbomb == "bomb":
                print("Sucess")
                con = input("Would you like to keep working? Y or N: ")
                self.love -= 5
                self.money += 5
            
            else:
                print("You failed.")
                self.love -= 5
                self.money -= 10
                con = input("Would you like to keep working? Y or N: ")

            if con.lower() == "n":
                break
            clear()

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
        clear()

    def sleep(self):
        if self.food >= 5:
            self.food -= 5
            self.tired -= 20
            if self.tired <= 0:
                self.tired = 0
            print("Succesfully Slept")
        else:
            print("Failed to Sleep")

petname = input("What would you like to name your pet? ")
pet = Pet(petname)

while True:
    print(f"{petname.title()}: Food - {pet.food} Level - {pet.level} XP - {pet.xp} Love - {pet.love} Health - {pet.hp} Tired - {pet.tired} Money - {pet.money}")
    action = int(input("What would you like to do? | 1 For Work | 2 for Feed | 3 For Walk | 4 For Sleep |"))
    if action == 1:
        pet.work()
    if action == 2:
        pet.feed()
    if action == 3:
        pet.walk()
    if action == 4:
        pet.sleep()
    if pet.xp >= 100:
        pet.xp = 0
        pet.level += 1
    clear()