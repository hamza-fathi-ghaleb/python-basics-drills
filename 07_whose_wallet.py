print ("Welcome to 'whose wallet?'")

names = input("You will give me a list of names, and I will pick a person to pay\nIf you're ready, enter the names separated by a comma:\n")
namet=names. split (", ")
number = len(namet)
import random
ran = random. randint (0,(number-1))
use = namet [ran]
print (f" Please ask ' { use } ' to take his wallet out. Dinner is on him")

