from datetime import datetime, timedelta
from logger import log_activity
from database import (
    search_student_db,
    search_book_db,
    add_transaction_db,
    get_all_transactions_db,
    search_transaction_db,
    delete_transaction_db,
    update_book_availability
)


def issue_book():
    student_id = input("Enter Student ID: ")
    book_id = input("Enter Book ID: ")

    # Check Student
    student = search_student_db(student_id)

    if not student:
        print("Student not found.")
        return

    # Check Book
    book = search_book_db(book_id)

    if not book:
        print("Book not found.")
        return

    # Check Availability
    if not book[3]:
        print("Book already issued.")
        return

    issue_date = datetime.now()
    due_date = issue_date + timedelta(days=14)

    add_transaction_db(
        student_id,
        book_id,
        issue_date.strftime("%Y-%m-%d"),
        due_date.strftime("%Y-%m-%d")
    )

    update_book_availability(book_id, 0)

    print("Book issued successfully!")
    log_activity(
        f"Book Issued - Student:{student_id} Book:{book_id}"
    )
    print(f"Issue Date : {issue_date.strftime('%Y-%m-%d')}")
    print(f"Due Date   : {due_date.strftime('%Y-%m-%d')}")


def view_transactions():

    transactions = get_all_transactions_db()

    if not transactions:
        print("No transactions found.")
        return

    print("\n===== ISSUED BOOKS =====")

    for transaction in transactions:

        print(f"Transaction ID : {transaction[0]}")
        print(f"Student ID     : {transaction[1]}")
        print(f"Book ID        : {transaction[2]}")
        print(f"Issue Date     : {transaction[3]}")
        print(f"Due Date       : {transaction[4]}")
        print("-" * 30)


def return_book():

    student_id = input("Enter Student ID: ")
    book_id = input("Enter Book ID: ")

    transaction = search_transaction_db(
        student_id,
        book_id
    )

    if not transaction:
        print("Transaction not found.")
        return

    due_date = datetime.strptime(
        transaction[4],
        "%Y-%m-%d"
    )

    today = datetime.now()

    late_days = max(
        0,
        (today - due_date).days
    )

    if late_days > 0:
        fine = late_days * 10

        print(f"Late Days : {late_days}")
        print(f"Fine      : ₹{fine}")

    else:
        print("No fine. Book returned on time.")

    delete_transaction_db(
        student_id,
        book_id
    )

    update_book_availability(
        book_id,
        1
    )

    print("Book returned successfully!")
    log_activity(
        f"Book Returned - Student:{student_id} Book:{book_id}"
    )


def view_student_books():

    student_id = input("Enter Student ID: ")

    transactions = get_all_transactions_db()

    found = False

    print("\n===== BORROWED BOOKS =====")

    for transaction in transactions:

        if transaction[1] == student_id:

            found = True

            book = search_book_db(
                transaction[2]
            )

            if book:

                print(f"Book ID  : {book[0]}")
                print(f"Title    : {book[1]}")
                print(f"Author   : {book[2]}")
                print(f"Due Date : {transaction[4]}")
                print("-" * 30)

    if not found:
        print("No books issued to this student.")