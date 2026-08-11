#Global variables
Library_ID = ["ADMIN","111","222","333","444","555","666","777","888","999"]
Book_list = {"book1" : 1,
             "book2" : 1,
             "book3" : 1,
             "book4" : 1,
             "book5" : 1 
             }
borrowed_book_list = {}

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
#to show the available books
    for book,copies in Book_list.items():
        print(book, copies)
    book = input("Please input the book you want to borrow: ").lower()
#to confirm that the book is avalible in library
    if book in Book_list:
        if Book_list[book] > 0:
            Book_list[book] -= 1
            print("You have borrowed", book)
            if book in borrowed_book_list:
                borrowed_book_list[book] += 1
            else:
                borrowed_book_list[book] = 1
        else:
            print("sorry the book you requested is currently unavalible. Please try again later.") 
    else:
       print("The requested book is not avalible in the library.please request other book")

#to return the borrowed books
def return_book():
    book = input("Please input the book you want to return: ").lower()
#to confirm that the book is borrowed by the user and update the book list accordingly
    if book in Book_list:
        if book in borrowed_book_list:
          borrowed_book_list[book] -= 1
          Book_list[book] += 1
          print("you have returned the book,thank you!!!")
          if borrowed_book_list[book] == 0:
             del borrowed_book_list[book]
        else:
            print("The book you are trying to return is not in your borrowed list.")
    else:
        print("The book you are returning is not registered in the library. Please check the book or go to the donate book section.")

#to check book list
def check_book_list():
    avalible = 0
    for book,copies in Book_list.items():
        if copies > 0:
            print(book,copies)
        else:
            avalible +=1
            if avalible == len(Book_list):
              print("No books are currently available in the library.")

#to donate books to library
def donate_book():
    book = input("Please input the name of the book you want to donate: ").lower()
    if book in Book_list:
        Book_list[book] += 1
    else:
        Book_list[book] = 1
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