is_Yemeni = input("Are you Yemeni? type 'yes' or 'no' "). lower()
if is_Yemeni =="yes":
    print("Good,This is the first step")
    is_18 = input("Are you above 18? type'yes' or 'no'"). lower()
    if is_18 =="yes":
        print("Congratulations, you can now own a card. ")
    elif is_18 =="no":
        print("Sorry, you have to be 18 or older\nPlease try again when you are 18")
    else:
        print(f"Sory,[1{is_18}] is not on the list to be entered")

elif is_Yemeni =="no":
    print("Sorry, The Yemeni card is given only to Yemenis. ")
else:
    print(f"Sorry,[{is_Yemeni}] is not on the list to be entered ")
