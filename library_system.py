
# Additional Exercise 1: Library Book Management System

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Library:

    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        book = Book(title, author)
        self.books.append(book)
        print(f"Book '{title}' successfully added.")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():

                if book.available:
                    book.available = False
                    print(f"You borrowed '{book.title}'.")
                else:
                    print("Book is already borrowed.")

                return

        print("Book does not exist.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():

                if not book.available:
                    book.available = True
                    print(f"'{book.title}' successfully returned.")
                else:
                    print("Book is already available.")

                return

        print("Book does not exist.")

    def display_books(self):
        print("\nLIBRARY BOOK LIST")

        for book in self.books:
            status = "Available" if book.available else "Borrowed"

            print(
                f"Title: {book.title} | "
                f"Author: {book.author} | "
                f"Status: {status}"
            )


library = Library()

number = int(input("Enter number of books to add: "))

for i in range(number):
    print(f"\nBook {i + 1}")

    title = input("Enter book title: ")
    author = input("Enter author: ")

    library.add_book(title, author)


while True:

    print("\n===== LIBRARY MENU =====")
    print("1. Borrow Book")
    print("2. Return Book")
    print("3. Display Books")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter book title to borrow: ")
        library.borrow_book(title)

    elif choice == "2":
        title = input("Enter book title to return: ")
        library.return_book(title)

    elif choice == "3":
        library.display_books()

    elif choice == "4":
        print("Exiting Library System.")
        break

    else:
        print("Invalid choice. Try again.")
