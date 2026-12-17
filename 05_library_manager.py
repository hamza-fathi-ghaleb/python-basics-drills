library =[]
f_book = input("Enter the name of a book you own:"). lower ()
if f_book:
    library. append (f_book)
else:
    print("Sorry, please enter a book name ")
c_book = input("Enter the name of another book you own (or press'Enter' to skip): "). lower ()
if c_book:
    library. append(c_book)
    print (f" Your Library: {library} ")
else:
    print (f" Your Library: {library} ")

Library_f =[]
th_book = input("Enter the name of a book you wish to have in the future:"). lower() 
if th_book:
    Library_f. append (th_book)
else:
    print("Sorry, please enter a book name ")

fo_book = input ("Enter the name of another book you wish to have (or press 'Enter' to skip):"). lower ()
if fo_book:
    Library_f. append (fo_book)
    print (f" Your Wishlist:{Library_f} ")
else:
    print (f"Your Wishlist:{Library_f} ")

a_book = input ("Enter the name of a book from your wishlist that you've acquired (or press 'Enter' to skip):"). lower ()
if a_book:
    if a_book in Library_f:
        Library_f. remove (a_book)
        library. append (a_book)
        print(f"Updated Library:{library}\nUpdated Wishlist:{Library_f} ")

    else:
        print (f"{(a_book)} is not among your wishes ")
        print(f"Updated Library:{library}\nUpdated Wishlist:{Library_f} ")
else:
    print(f"Updated Library:{library}\nUpdated Wishlist:{Library_f} ")
library_t =[]
book_t = input("Enter the name of a book from your library you wish to donate (or press 'Enter' to skip):"). lower ()
if book_t:
    if book_t in library :
        library. remove (book_t)
        print (f"Final Library after Donations:{library} ")
    else:
        print (f"You do not own {book_t} to donate ")
        print (f" Your library:{library}")
else:
    print (f" Your library:{library}")
