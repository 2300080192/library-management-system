import sqlite3

def get_connection():
    return sqlite3.connect("library.db")

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Students
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)

    # Books
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            available INTEGER NOT NULL
        )
    """)

    # Transactions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions(
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,

            student_id TEXT NOT NULL,
            book_id TEXT NOT NULL,

            issue_date TEXT NOT NULL,
            due_date TEXT NOT NULL,

            FOREIGN KEY(student_id)
                REFERENCES students(id),

            FOREIGN KEY(book_id)
                REFERENCES books(id)
        )
    """)

    conn.commit()
    conn.close()

    
def add_student_db(student):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (id, name, department, year)
        VALUES (?, ?, ?, ?)
    """, (
        student["id"],
        student["name"],
        student["department"],
        student["year"]
    ))

    conn.commit()
    conn.close()

def get_all_students_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
    """)

    students = cursor.fetchall()

    conn.close()

    return students

def search_student_db(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    conn.close()

    return student

def update_student_db(student_id, name, department, year):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, department = ?, year = ?
        WHERE id = ?
    """, (
        name,
        department,
        year,
        student_id
    ))

    conn.commit()
    conn.close()

def delete_student_db(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))

    conn.commit()
    conn.close()

def add_book_db(book):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO books
        (id, title, author, available)
        VALUES (?, ?, ?, ?)
    """, (
        book["id"],
        book["title"],
        book["author"],
        1
    ))

    conn.commit()
    conn.close()

def get_all_books_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM books
    """)

    books = cursor.fetchall()

    conn.close()

    return books

def search_book_db(book_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM books
        WHERE id = ?
    """, (book_id,))

    book = cursor.fetchone()

    conn.close()

    return book

def update_book_db(book_id, title, author):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?
        WHERE id = ?
    """, (
        title,
        author,
        book_id
    ))

    conn.commit()
    conn.close()

def delete_book_db(book_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM books
        WHERE id = ?
    """, (book_id,))

    conn.commit()
    conn.close()

def add_transaction_db(
    student_id,
    book_id,
    issue_date,
    due_date
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (
            student_id,
            book_id,
            issue_date,
            due_date
        )
        VALUES (?, ?, ?, ?)
    """, (
        student_id,
        book_id,
        issue_date,
        due_date
    ))

    conn.commit()
    conn.close()

def get_all_transactions_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM transactions
    """)

    transactions = cursor.fetchall()

    conn.close()

    return transactions

def search_transaction_db(
    student_id,
    book_id
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM transactions
        WHERE student_id = ?
        AND book_id = ?
    """, (
        student_id,
        book_id
    ))

    transaction = cursor.fetchone()

    conn.close()

    return transaction

def delete_transaction_db(
    student_id,
    book_id
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM transactions
        WHERE student_id = ?
        AND book_id = ?
    """, (
        student_id,
        book_id
    ))

    conn.commit()
    conn.close()

def update_book_availability(
    book_id,
    available
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET available = ?
        WHERE id = ?
    """, (
        available,
        book_id
    ))

    conn.commit()
    conn.close()