str_length = input("please type length :\n")
str_width = input("please type width:\n")
str_much = input("How much for 1 mater ?\n")
length = float(str_length)
width = float(str_width)
much = float(str_much)
area = length * width
str_area = str(area)
much_all = area * much
str_much_all = str(much_all)
print("The total area is: " + str_area)
print("Give the guy: $" + str_much_all)
