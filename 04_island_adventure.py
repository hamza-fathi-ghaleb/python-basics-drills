print("""
           .@%.       @@@@@@@@@@@@@@:       #@-
         :@@@@      @@@@@@@@@@@@@@@@@@.     #@@@+
             .@@ .@@@@@@@@@@@@@@@@@@@@@@: *@-
                 .@@@@ :@@@@@@@@@@..#@@@:
        .........-@@@@    %@@@@@.  .#@@@-.  .......
                 :@@@@@@@@@@@@@@@@@@@@@@:
             .@@.  .@@@@@@@@ .#@@@@@@@-  .*@-
         .@@@@        @@@@@@@@@@@@@@:       #@@@+
           :@@.      .@@@@: @@- %@@@-       #@-

   """) 

print(" Welcome to my island!")
print("There are two doors in front of you. 🚪 a red door and 🚪 a blue dor ")
door = input("Which door do you want to open? red or blue? ").lower()
if door =="blue":
    print(" Oops! You chose the crocodile door. 🐊 🐊 🐊\nGame over!")
elif door =="red":
    print("Great! now you entered entered a room.\nyou found three boxes: 🎁 white, 🎁 black, 🎁 green")
    box = input("Which box do you open? ").lower()
    if box =="white":
        print("Oops! You opened a box filled with snakes 🐍🐍🐍")
    elif box =="black" :
        print("Oops! You opened a box filled with spiders 🕷️ 🕷️")
    elif box =="green":
        print("Congratulations! You found the treasure 💰 💰 💰")
    else:
        print("Invalid choice! 🤷 🤷 🤷")
else:
    print("Invalid choice! 🤷 🤷 🤷")
