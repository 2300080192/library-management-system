from datetime import datetime

from database import (
    get_all_students_db,
    get_all_books_db,
    get_all_transactions_db
)

def total_students():

    students = get_all_students_db()

    print(f"\nTotal Students : {len(students)}")

def total_books():

    books = get_all_books_db()

    print(f"\nTotal Books : {len(books)}")

def available_books():

    books = get_all_books_db()

    count = 0

    for book in books:

        if book[3]:
            count += 1

    print(f"\nAvailable Books : {count}")


def issued_books():

    transactions = get_all_transactions_db()

    print(f"\nIssued Books : {len(transactions)}")

def overdue_books():

    transactions = get_all_transactions_db()

    count = 0

    today = datetime.now()

    for transaction in transactions:

        due_date = datetime.strptime(
            transaction[4],
            "%Y-%m-%d"
        )

        if today > due_date:
            count += 1

    print(f"\nOverdue Books : {count}")

def full_report():

    students = get_all_students_db()
    books = get_all_books_db()
    transactions = get_all_transactions_db()

    available = 0

    for book in books:

        if book[3]:
            available += 1

    overdue = 0

    today = datetime.now()

    for transaction in transactions:

        due_date = datetime.strptime(
            transaction[4],
            "%Y-%m-%d"
        )

        if today > due_date:
            overdue += 1

    print("\n===== LIBRARY REPORT =====")

    print(f"Total Students  : {len(students)}")
    print(f"Total Books     : {len(books)}")
    print(f"Available Books : {available}")
    print(f"Issued Books    : {len(transactions)}")
    print(f"Overdue Books   : {overdue}")




