import random
print ("Welcome to the Rock, Paper, Scissors game:")
f = input ("Press Enter to continue or type (Help) for the rules  l").lower() 
if f == "help": 
    print("""      
     ********** RULES **********
     1) You choose and the computer chooses
     2) Rock smashes Scissors -> Rock wins
     3) Scissors cut Paper -> Scissors win
     4) Paper covers Rock -> Paper wins
            """ )      
elif f !="" : 
    print ("Please follow the instructions. ") 
choose = input ("Enter your choice (rock, paper, scissors):").lower () 
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''
scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

if choose not in ["scissors","paper","rock"] : 
    print ("Only (rock, paper, scissors) can be inserted. ") 
else:  
    ran = random. choice (["scissors","paper","rock"] ) 
    ch={"rock":rock,"paper":paper,"scissors":scissors} 
    print(f"You chose:") 
    print (ch[choose]) 
    print(f"Computer chose:") 
    print (ch[ran]) 
    if ran == choose: 
        print ("It's a draw ") 
    elif (  
        (choose =="rock" and ran== "paper") 
        or( choose== "paper"  and ran =="scissors") 
         or( choose =="scissors" and ran =="rock") 
        ): 

        print (f"You lost,{ran} beats {choose} ") 
    else: 
        print (f"You won, {choose} beats {ran} ") 


    
