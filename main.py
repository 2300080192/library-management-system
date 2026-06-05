from students import (add_student,view_students,search_student,delete_student,update_student)
from books import (add_book,view_books,search_book,update_book,delete_book)
from transactions import (issue_book,view_transactions,return_book,view_student_books)
from reports import (total_students,total_books,available_books,issued_books,overdue_books,full_report)
from database import create_tables

create_tables()

from students import (
    add_student,
    view_students,
    search_student,
    delete_student,
    update_student
)

from books import (
    add_book,
    view_books,
    search_book,
    update_book,
    delete_book
)

from transactions import (
    issue_book,
    view_transactions,
    return_book,
    view_student_books
)

from reports import (
    total_students,
    total_books,
    available_books,
    issued_books,
    overdue_books,
    full_report
)

def student_menu():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "0":
            break

        else:
            print("Invalid choice")

def book_menu():
    while True:
        print("\n===== BOOK MANAGEMENT =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "0":
            break

        else:
            print("Invalid choice")

def transaction_menu():
    while True:
        print("\n===== TRANSACTION MANAGEMENT =====")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Transactions")
        print("4. View Student Books")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            issue_book()

        elif choice == "2":
            return_book()

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            view_student_books()

        elif choice == "0":
            break

        else:
            print("Invalid choice")

def reports_menu():

    while True:

        print("\n===== REPORTS =====")
        print("1. Total Students")
        print("2. Total Books")
        print("3. Available Books")
        print("4. Issued Books")
        print("5. Overdue Books")
        print("6. Full Report")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            total_students()

        elif choice == "2":
            total_books()

        elif choice == "3":
            available_books()

        elif choice == "4":
            issued_books()

        elif choice == "5":
            overdue_books()

        elif choice == "6":
            full_report()

        elif choice == "0":
            break

        else:
            print("Invalid choice")

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Student Management")
    print("2. Book Management")
    print("3. Transaction Management")
    print("4. Reports")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        student_menu()

    elif choice == "2":
        book_menu()

    elif choice == "3":
        transaction_menu()
    
    elif choice == "4":
        reports_menu()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")

