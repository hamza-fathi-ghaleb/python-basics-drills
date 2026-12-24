print("\n***** Welcome to iShop calculator *****\n")
items =[] 
price_of_items =[] 
numbers = int(input("How many items are there in your basket today ? "))
print("\nLet's get to counting them .... ")
for number in range(1,(numbers + 1)):  
    item = input(f"Please tell me the name of the item number {number} ")
    price = float(input(f"What is the price of {item}\n$ ")) 
    items.append(item) 
    price_of_items.append(price) 
qi = input("\nWould you like to see your entire basket items? (Yes or No) ").lower() 
if qi == "yes" : 
    print(items) 
qp = input("\nWould you like to see how much it'll cost? (Yes or No) ").lower() 
if qp =="yes": 
    print(f"Buying these items will cost:\n{sum(price_of_items)} $") 

