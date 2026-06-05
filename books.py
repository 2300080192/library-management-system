from database import (add_book_db,get_all_books_db,search_book_db,update_book_db,delete_book_db)
from logger import log_activity
def add_book():
    while True:
        book_id = input("Enter Book ID: ").strip()

        if book_id:
            break

        print("Book ID cannot be empty.")

    existing_book = search_book_db(book_id)

    if existing_book:
        print("Book ID already exists!")
        return

    while True:
        title = input("Enter Book Title: ").strip()

        if title:
            break

        print("Title cannot be empty.")

    while True:
        author = input("Enter Author Name: ").strip()

        if author:
            break

        print("Author name cannot be empty.")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }

    add_book_db(book)

    print("Book added successfully!")
    log_activity(
        f"Book Added - ID:{book_id}"
    )
    
def view_books():

    books = get_all_books_db()

    if not books:
        print("No books found.")
        return

    print("\n===== BOOK LIST =====")

    for book in books:

        print(f"Book ID   : {book[0]}")
        print(f"Title     : {book[1]}")
        print(f"Author    : {book[2]}")
        print(f"Available : {'Yes' if book[3] else 'No'}")
        print("-" * 30)

def search_book():

    book_id = input("Enter Book ID to search: ")

    book = search_book_db(book_id)

    if book:
        print(f"Book ID   : {book[0]}")
        print(f"Title     : {book[1]}")
        print(f"Author    : {book[2]}")
        print(f"Available : {'Yes' if book[3] else 'No'}")
    else:
        print("Book not found.")


def update_book():

    book_id = input("Enter Book ID to update: ")

    book = search_book_db(book_id)

    if not book:
        print("Book not found.")
        return

    print("\nCurrent Details")
    print(f"Title  : {book[1]}")
    print(f"Author : {book[2]}")

    title = input("Enter New Title: ")
    author = input("Enter New Author: ")

    update_book_db(
        book_id,
        title,
        author
    )

    print("Book updated successfully!")


def delete_book():

    book_id = input("Enter Book ID to delete: ")

    book = search_book_db(book_id)

    if not book:
        print("Book not found.")
        return

    delete_book_db(book_id)

    print("Book deleted successfully!")
    log_activity(
        f"Book Deleted - ID:{book_id}"
    )
