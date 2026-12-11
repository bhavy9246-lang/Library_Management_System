
from library import Library

library = Library()

while True:
    print("\n====================")
    print("LIBRARY MANAGEMENT SYSTEM")
    print("========================")

    print("1. Add new book")
    print("2. View all books")
    print("3. Search book")
    print("4. Issue book")
    print("5. Return book")
    print("6. Delete book")
    print("7. View available books")
    print("8. View issued books")
    print("9. Exit")

    print("=============================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.delete_book()

    elif choice == "7":
        library.available_books()

    elif choice == "8":
        library.issued_books()

    elif choice == "9":
        print("\nThank you for using Library Management System")
        break

    else:
        print("Invalid choice! Please try again.")
