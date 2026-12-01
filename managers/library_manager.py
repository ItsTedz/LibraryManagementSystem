import sqlite3
from datetime import date

from models.book import Book
from models.loan import Loan
from managers.database_manager import DatabaseManager


class LibraryManager:

    def __init__(self):
        self.database = DatabaseManager()

        # Dictionary: ISBN is the key
        self.books_by_isbn = {}

        # List: used for displaying and processing books
        self.book_list = []

        self.load_books()

    def load_books(self):
        """Load books from the database into memory."""

        records = self.database.get_all_books()

        self.books_by_isbn.clear()

        for record in records:
            book = Book(
                record["isbn"],
                record["title"],
                record["author"],
                record["category"],
                record["publication_year"]
            )

            book.available = bool(record["available"])

            self.books_by_isbn[book.isbn] = book

        self.book_list = list(self.books_by_isbn.values())

    def add_book(self, book):
        """Add a new book to the library."""

        if not all([
            book.isbn.strip(),
            book.title.strip(),
            book.author.strip(),
            book.category.strip()
        ]):
            raise ValueError("All book details are required.")

        if book.isbn in self.books_by_isbn:
            raise ValueError("A book with this ISBN already exists.")

        if not isinstance(book.publication_year, int):
            raise ValueError("Publication year must be a number.")

        if book.publication_year < 1 or book.publication_year > date.today().year:
            raise ValueError("Invalid publication year.")

        self.database.add_book(book)

        self.books_by_isbn[book.isbn] = book
        self.book_list.append(book)

    def remove_book(self, isbn):
        """Remove a book if it has no borrowing history."""

        if isbn not in self.books_by_isbn:
            raise ValueError("Book not found.")

        if self.database.get_active_loan(isbn):
            raise ValueError("This book is currently borrowed.")

        try:
            removed = self.database.remove_book(isbn)

        except sqlite3.IntegrityError:
            raise ValueError(
                "This book has borrowing history and cannot be deleted."
            )

        if removed:
            del self.books_by_isbn[isbn]
            self.book_list = [
                book for book in self.book_list
                if book.isbn != isbn
            ]

            return True

        return False

    def search_by_isbn(self, isbn):
        """Find a book using dictionary lookup."""

        return self.books_by_isbn.get(isbn)

    def search_books(self, keyword):
        """Linear search by title or author."""

        keyword = keyword.strip().lower()

        if not keyword:
            return []

        results = []

        for book in self.book_list:

            if (keyword in book.title.lower()
                    or keyword in book.author.lower()):

                results.append(book)

        return results

    def borrow_book(self, isbn, borrower_name):
        """Create a loan for an available book."""

        book = self.search_by_isbn(isbn)

        if book is None:
            raise ValueError("Book not found.")

        if not borrower_name.strip():
            raise ValueError("Borrower name is required.")

        if not book.available:
            raise ValueError("This book is already borrowed.")

        loan = Loan(
            None,
            isbn,
            borrower_name.strip()
        )

        loan_id = self.database.add_loan(loan)

        self.database.update_availability(isbn, False)

        book.available = False
        loan.loan_id = loan_id

        return loan

    def return_book(self, isbn):
        """Return a borrowed book."""

        book = self.search_by_isbn(isbn)

        if book is None:
            raise ValueError("Book not found.")

        active_loan = self.database.get_active_loan(isbn)

        if active_loan is None:
            raise ValueError("This book is not currently borrowed.")

        returned = self.database.mark_loan_returned(
            active_loan["loan_id"],
            date.today()
        )

        if not returned:
            raise ValueError("Unable to complete the return.")

        self.database.update_availability(isbn, True)

        book.available = True

        return True

    def get_all_books(self):
        """Return all books currently stored in memory."""

        return self.book_list

    def get_statistics(self):
        """Return library statistics."""

        total_books = len(self.book_list)

        available_books = sum(
            1 for book in self.book_list if book.available
        )

        borrowed_books = total_books - available_books

        return {
            "total": total_books,
            "available": available_books,
            "borrowed": borrowed_books
        }
