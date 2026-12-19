print ("Welcome to place the rabbit")
existing =[['🍀','🍀','🍀'],['🍀','🍀','🍀'],['🍀','🍀','🍀']]
print (f"{existing[0]}\n{existing[1]}\n{existing[2]}")
print ("Where should the rabbit go? 🐇")
number= input ("Please choose a row and a column: ")
f = int(number[0]) -1
c = int (number[1]) -1
existing[f].remove ('🍀')
existing[f]. insert (c,'🐇')
print (f"{existing[0]}\n{existing[1]}\n{existing[2]}")

 #: يمكن الكتابة هكذا بدل السطر الثامن والتاسع
# existing[f][c]= '🐇'
