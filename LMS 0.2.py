Library_ID = ["ADMIN","111","222","333","444","555","666","777","888","999"]
Book_list = ["Book1","Book2","Book3","Book4","Book5"]

confirmation = (input("Please input your Library id to confirm identity: ")) 

 #Add a check to see if the inputted Library ID is in the list of valid IDs
if confirmation not in Library_ID:
        print("Access denied. Invalid Library ID.") 
else:
    print("Access granted. Welcome to the Library Management System.")
   
#To keep the program running until the user decides to exit
    while True:
            
#To check user's requirment, whether to borrow or return a book
         action = input("Do you want to borrow book or return book or just to see the book list? (borrow/return/check list): ")
 
#if user want to borrow book then to processed it.
         if action == "borrow":
          print(Book_list)
          Books = input("Please input the book you want to borrow: ")
          if Books in Book_list:
           Book_list.remove(Books)
           print("You have borrowed",Books)
          else:
           print("Sorry, the book you requested is not available. Please try again.")

         if action == "return":
          print(Book_list)
          returns = input("Please input the book you want to return: ")
          if returns not in Book_list:
             Book_list.append(returns)
             print("You have returned", returns)

         if action == "check list":
          print("Available books:", Book_list)


         action = input("Do you want to Exit? (Yes/No): ")
         if action== "Yes":
          print("Thank you for using the Library Management System. Goodbye!")
          break
         
         else:
          print("Welcome back to the Library Management System")
    