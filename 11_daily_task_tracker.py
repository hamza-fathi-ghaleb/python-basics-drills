tasks = input("\nEnter your tasks for today separated by a comma:\n").split(", ")
success =[] 
ongoing = []
for x in tasks: 
    print(f"\n{x}\n") 
    ansar = input(f"Did you finish {x} alredy? (Yes or No)\n"). lower() 
    if ansar =="yes": 
        print("Nice Job") 
        print("---------------")
        success. append(x) 
    else: 
        print("Try not to put it off") 
        print("---------------")
        ongoing.append(x) 
progress = input("Do you want to see your today's progress? (yes, no)\n").lower() 
if progress =="yes": 
    print(f""" 
                  ********* Done Tasks ********
                    
            {success} 
            
                  ********* Ongoing Tasks ********
                    
            {ongoing} 
               """) 

        
