import os
#MINTsprint ENGLISH-KOREAN aid tool

#word list
dict = {"dog": "",
        "bed": "",
        "tree": "",
        "horse": "",
        "sun": "",
        "fork": "",
        "cake": "",
        "bear": "",
        "door": "",
        "apple": "",
        "chair": "",
        "book": "",
        "fish": "",
        "grapes": "",
        "scissors": "",
        "watch": "",
        "key": "",
        "bone": "",
        "cloud": "",
        "zipper": "",
        "plane": "",
        "moon": "",
        "butterfly": "",
        "glove": "",
        "drum": "",
        "rainbow": "",
        "leaf": "",
        "hat": "",
        "candle": "",
        "bridge": "",
        "tie": "",
        "clown": "",
        "feather": "",
        "basket": "",
        "iron": "",
        "scarf": "",
        "cage": "",
        "nurse": "",
        "snail": "",
        "arrow": "",
        "lightbulb": "",
        "nest": "",
        "kite": "",
        "pacifier/binky": "",
        "crown": "",
        "parachute": "",
        "ostridge": "",
        "lock": "",
        "whale": "",
        "see-saw": "",
        "well": "",
        "flashlight": "",
        "screw": "",
        "peacock": "",
        "saw": "",
        "tweezers": "",
        "pomegranate": "",
        "wig": "",
        "anchor": "",
        "sling-shot": "",
        "plug": "",
        "rake": "",
        "jug, pitcher": "",
        "funnel": "",
        "radish": "",
        "dustpan": "",
        "eel": "",
        "flipper, fin": "",
        "blinds": "",
        "cheese grater": "",
        "hinge": "",
        "gauge": "",
        "thimble": "",
        "wind/mast": "",
        "leveler": "",
        "mortar, pestle": "",
        "anvil": "",
        "bellows": "",
        "spoke": "",
        "axle": ""
        }

def looper():
    count = 0
    for x in dict:
        count += 1
        print (count)
        print(x)
        ans = str((input("y/n: ")))
        
        if (ans == "n"):
            wrong = str(input(("enter wrong word or leave empty: ")))
            dict[x] = "n" + ", " + wrong.lower()
                
    while True:
        prompt = int(input(("press 0 to quit, or 1 to go back to a word to change it: ")))
        
        if (prompt == 0):
            break
        
        elif (prompt == 1):
            index = str(input("type a key: "))
            wrong = str(input(("enter wrong word or leave empty: ")))
            dict[index] = "n" + ", " + wrong.lower()

        else:
            print("try again pls")

def filewrite():
    score = 80
    filename = str(input("enter file name: ")) + ".txt"
    file = open(filename, 'w')
    count = 0
    for x in dict.values():
        if x and x[0] == "n":
            score -= 1
    file.write("Score: " + str(score) + "\n" + "\n")
    for k, v in dict.items():
        file.write(str(count) + ". " + str(k) + ' >>> ' + str(v) + '\n')
        count += 1
    file.close()

looper()
filewrite()
    


