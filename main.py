import csv
import os

books = []

# Load books from CSV file
def load_books():
    if os.path.exists("library.csv"):
        with open("library.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            for book in reader:
                books.append(book)


# Save books to CSV file
def save_books():
    with open("library.csv", "w", newline="") as file:
        fields = ["id", "title", "author", "status"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(books)


# Add a new book
def add_book():
    title = input("Title: ")
    author = input("Author: ")

    numbers = [
        int(book["id"][1:])
        for book in books
        if book["id"].startswith("B") and book["id"][1:].isdigit()
    ]
    book_id = "B" + str(max(numbers, default=100) + 1)

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "status": "Available"
    }

    books.append(book)
    print("Book added successfully. ID:", book_id)


# Issue a book
def issue_book():
    book_id = input("Book ID: ")

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Issued":
                print("Book is already issued.")
                return

            member = input("Member: ")
            book["status"] = "Issued"
            print("Book issued to", member)
            return

    print("Book ID not found.")


# Return a book
def return_book():
    book_id = input("Book ID: ")

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                print("Book is already available.")
                return

            book["status"] = "Available"
            print("Book returned successfully.")
            return

    print("Book ID not found.")


# Search books by title or author
def search_book():
    key = input("Search title/author: ").lower()
    found = False

    for book in books:
        if key in book["title"].lower() or key in book["author"].lower():
            print(
                book["id"], "|", book["title"],
                "|", book["author"], "|", book["status"]
            )
            found = True

    if not found:
        print("No book found.")


# Display all books
def view_all():
    if not books:
        print("No books available.")
        return

    for book in books:
        print(
            book["id"], "|", book["title"],
            "|", book["author"], "|", book["status"]
        )


# Main program
load_books()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View All Books")
    print("6. Exit")

    choice = input("Choose option (1-6): ")

    if choice == "1":
        add_book()
    elif choice == "2":
        issue_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        search_book()
    elif choice == "5":
        view_all()
    elif choice == "6":
        save_books()
        print("Data saved successfully!")
        print("Thank you for using Library Management System.")
        break
    else:
        print("Invalid option!")
