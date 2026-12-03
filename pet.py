def luka():
    luka = "custody"
    doncic = "battle"
    iss = "luka"
    the = "is"
    current = "the"
    mvp = "goat"
    print(f"{luka} {doncic} {iss} {the} {current} {mvp}")

class Pet:
    def __init__(self, name, xp = 0, food = 50, level = 0, love = 50, hp = 100, tired = 10, multi = 1):
        self.name = name
        self.xp = xp
        self.food = food
        self.level = level
        self.love = love
        self.hp = hp
        self.tired = tired
        self.multi = 1 + love/20

    def walk(self):
        if self.food >= 10:
            print("Going on a walk.")
            self.food -= 10
            self.love += 10 * self.multi
            print(f"Sucessful")
            print(self.love, self.food)
        else:
            print("Your pet is too hungry to go on a walk.")

cat = Pet("cat")
cat.walk()