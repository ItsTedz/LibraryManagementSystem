import sqlite3
from pathlib import Path


class DatabaseManager:
    def __init__(self):
        # Create the database folder if it does not exist
        project_folder = Path(__file__).resolve().parent.parent
        data_folder = project_folder / "data"

        data_folder.mkdir(exist_ok=True)

        self.database_path = data_folder / "library.db"

        self.create_tables()

    def connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def create_tables(self):
        with self.connect() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    isbn TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    category TEXT NOT NULL,
                    publication_year INTEGER NOT NULL,
                    available INTEGER NOT NULL DEFAULT 1
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS loans (
                    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    isbn TEXT NOT NULL,
                    borrower_name TEXT NOT NULL,
                    borrow_date TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    return_date TEXT,
                    FOREIGN KEY (isbn) REFERENCES books(isbn)
                )
            """)

    def add_book(self, book):
        with self.connect() as connection:
            connection.execute("""
                INSERT INTO books
                (isbn, title, author, category, publication_year, available)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                book.isbn,
                book.title,
                book.author,
                book.category,
                book.publication_year,
                int(book.available)
            ))

    def get_all_books(self):
        with self.connect() as connection:
            cursor = connection.execute("""
                SELECT * FROM books
            """)

            columns = [description[0] for description in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

    def get_book_by_isbn(self, isbn):
        with self.connect() as connection:
            cursor = connection.execute("""
                SELECT * FROM books WHERE isbn = ?
            """, (isbn,))

            row = cursor.fetchone()

            if row is None:
                return None

            columns = [description[0] for description in cursor.description]
            return dict(zip(columns, row))

    def remove_book(self, isbn):
        with self.connect() as connection:
            cursor = connection.execute("""
                DELETE FROM books WHERE isbn = ?
            """, (isbn,))

            return cursor.rowcount > 0

    def update_availability(self, isbn, available):
        with self.connect() as connection:
            cursor = connection.execute("""
                UPDATE books
                SET available = ?
                WHERE isbn = ?
            """, (int(available), isbn))

            return cursor.rowcount > 0

    def add_loan(self, loan):
        with self.connect() as connection:
            cursor = connection.execute("""
                INSERT INTO loans
                (isbn, borrower_name, borrow_date, due_date, return_date)
                VALUES (?, ?, ?, ?, ?)
            """, (
                loan.isbn,
                loan.borrower_name,
                loan.borrow_date.isoformat(),
                loan.due_date.isoformat(),
                None
            ))

            return cursor.lastrowid

    def get_active_loan(self, isbn):
        with self.connect() as connection:
            cursor = connection.execute("""
                SELECT * FROM loans
                WHERE isbn = ? AND return_date IS NULL
            """, (isbn,))

            row = cursor.fetchone()

            if row is None:
                return None

            columns = [description[0] for description in cursor.description]
            return dict(zip(columns, row))

    def mark_loan_returned(self, loan_id, return_date):
        with self.connect() as connection:
            cursor = connection.execute("""
                UPDATE loans
                SET return_date = ?
                WHERE loan_id = ? AND return_date IS NULL
            """, (return_date.isoformat(), loan_id))

            return cursor.rowcount > 0
