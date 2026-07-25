#Global variables
Library_ID = ["ADMIN","111","222","333","444","555","666","777","888","999"]
Book_list = ["book1","book2","book3","book4","book5"]

#to confirm indentity of user
def check_library_id():
    User_id = input("Please input your Library id to confirm identity: ")
    if User_id in Library_ID:
        print("Access granted. Welcome to the Library Management System.")
        return True
    else:
        print("Access denied. Invalid Library ID.")
        return False
#to borrow books
def borrow_book():
    print(Book_list)
    book = input("Please input the book you want to borrow: ").lower()
    if book in Book_list:
        Book_list.remove(book)
        print("You have borrowed", book)
    else:
        print("sorry the book you requested is currently unavalible. Please try again later.")    

#to return the borrowed books
def return_book():
    book = input("Please input the book you want to return: ").lower()
    if book not in Book_list:
        Book_list.append(book)
        print("You have returned", book)
    else:
        print("The book you trying to return is never borrowed or already returned. Please check the book name and try again.")

#to check book list
def check_book_list():
    print("Available books:", Book_list)


#to donate books to library
def donate_book():
    book = input("Please input the name of the book you want to donate: ").lower()
    if book not in Book_list:
        Book_list.append(book)
        print("Thank you for donating", book, "to the library.")

#to leave the program
def exit_program():
    print("Thank you for using the Library Management System.waiting for your next arrival. Mother Ananda bless you ~_~!")
    return True
     
#to run the program
def main():
    if not check_library_id():return

    while True:
       action = input("want to borrow,return,check book list or want to donate book? (borrow/return/check list/donate/exit): ").lower()
       if action == "borrow":
        borrow_book()
       elif action == "return":
        return_book()
       elif action == "check list":
        check_book_list()
       elif action == "donate":
        donate_book()
       elif action == "exit":
        if  exit_program():
            break

main()