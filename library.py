
from book import book


class Library:

    def __init__(self):
        self.books = []

    # Find Book
    def find_book(self, book_id):
        for b in self.books:
            if b.book_id.lower() == book_id.lower():
                return b
        return None

    # Add Book
    def add_book(self):
        print("\n--- ADD NEW BOOK ---")

        book_id = input("Enter book ID: ").strip()

        if not book_id:
            print("Book ID cannot be empty!")
            return

        if self.find_book(book_id):
            print("Book ID already exists!")
            return

        name = input("Enter book name: ").strip()
        author = input("Enter Author Name: ").strip()

        if not name or not author:
            print("Book name and author are required!")
            return

        new_book = book(book_id, name, author)
        self.books.append(new_book)

        print("\nBOOK Added Successfully!")

    # View All Books
    def view_books(self):
        print("\n--- ALL BOOKS ---")

        if not self.books:
            print("Library is Empty!")
            return

        for b in self.books:
            b.display()

        print("Total books:", len(self.books))

    # Search Book
    def search_book(self):
        print("\n--- SEARCH BOOK ---")

        keyword = input("Enter book ID or name: ").strip().lower()

        if not keyword:
            print("Please enter a search value!")
            return

        found = False

        for b in self.books:
            if (keyword in b.book_id.lower()
                    or keyword in b.name.lower()):
                b.display()
                found = True

        if not found:
            print("Book Not Found!")

    # Issue Book
    def issue_book(self):
        print("\n--- ISSUE BOOK ---")

        book_id = input("Enter Book ID: ").strip()
        b = self.find_book(book_id)

        if b is None:
            print("BOOK NOT FOUND!")
            return

        if b.available:
            b.available = False
            print("BOOK ISSUED SUCCESSFULLY!")
            print("ISSUED BOOK:", b.name)
        else:
            print("This Book Is Already Issued!")

    # Return Book
    def return_book(self):
        print("\n--- RETURN BOOK ---")

        book_id = input("Enter Book ID: ").strip()
        b = self.find_book(book_id)

        if b is None:
            print("BOOK NOT FOUND!")
            return

        if not b.available:
            b.available = True
            print("BOOK RETURNED SUCCESSFULLY!")
            print("RETURNED BOOK:", b.name)
        else:
            print("This Book Is Already Available!")

    # Delete Book
    def delete_book(self):
        print("\n--- DELETE BOOK ---")

        book_id = input("Enter Book ID: ").strip()
        b = self.find_book(book_id)

        if b is None:
            print("BOOK NOT FOUND!")
            return

        b.display()

        confirm = input("Are you sure? (yes/no): ").lower().strip()

        if confirm == "yes":
            self.books.remove(b)
            print("BOOK DELETED SUCCESSFULLY!")
        else:
            print("Delete Cancelled!")

    # Available Books
    def available_books(self):
        print("\n--- AVAILABLE BOOKS ---")

        found = False

        for b in self.books:
            if b.available:
                b.display()
                found = True

        if not found:
            print("NO AVAILABLE BOOKS!")

    # Issued Books
    def issued_books(self):
        print("\n--- ISSUED BOOKS ---")

        found = False

        for b in self.books:
            if not b.available:
                b.display()
                found = True

        if not found:
            print("NO ISSUED BOOKS!")
