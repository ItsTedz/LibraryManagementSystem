import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from models.book import Book
from managers.library_manager import LibraryManager
from algorithms.sorting import merge_sort
from algorithms.searching import binary_search


class LibraryGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.manager = LibraryManager()

        self.setup_styles()
        self.create_widgets()
        self.refresh_books()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "Title.TLabel",
            font=("Arial", 22, "bold")
        )

        style.configure(
            "Stats.TLabel",
            font=("Arial", 13, "bold")
        )

    def create_widgets(self):

        # Main heading
        heading = ttk.Label(
            self.root,
            text="Library Management System",
            style="Title.TLabel"
        )
        heading.pack(pady=20)

        # Statistics section
        stats_frame = ttk.Frame(self.root)
        stats_frame.pack(fill="x", padx=20, pady=10)

        self.total_label = ttk.Label(
            stats_frame, style="Stats.TLabel"
        )
        self.total_label.pack(side="left", padx=20)

        self.available_label = ttk.Label(
            stats_frame, style="Stats.TLabel"
        )
        self.available_label.pack(side="left", padx=20)

        self.borrowed_label = ttk.Label(
            stats_frame, style="Stats.TLabel"
        )
        self.borrowed_label.pack(side="left", padx=20)

        # Search section
        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=20, pady=15)

        ttk.Label(
            search_frame,
            text="Search books:"
        ).pack(side="left", padx=5)

        self.search_entry = ttk.Entry(
            search_frame, width=35
        )
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_books
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_books
        ).pack(side="left", padx=5)

        # Book table
        table_frame = ttk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "ISBN",
            "Title",
            "Author",
            "Category",
            "Year",
            "Availability"
        )

        self.book_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.book_table.heading(
                column,
                text=column
            )

            self.book_table.column(
                column,
                width=140,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.book_table.yview
        )

        self.book_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.book_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Buttons section
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=20)

        ttk.Button(
            button_frame,
            text="Add Book",
            command=self.add_book
        ).pack(side="left", padx=7)

        ttk.Button(
            button_frame,
            text="Remove Book",
            command=self.remove_book
        ).pack(side="left", padx=7)

        ttk.Button(
            button_frame,
            text="Borrow Book",
            command=self.borrow_book
        ).pack(side="left", padx=7)

        ttk.Button(
            button_frame,
            text="Return Book",
            command=self.return_book
        ).pack(side="left", padx=7)

        ttk.Button(
            button_frame,
            text="Sort by Title",
            command=self.sort_books
        ).pack(side="left", padx=7)

        ttk.Button(
            button_frame,
            text="Exit",
            command=self.root.destroy
        ).pack(side="left", padx=7)

    def refresh_books(self, books=None):
        """Refresh the book table and statistics."""

        if books is None:
            books = self.manager.get_all_books()

        for item in self.book_table.get_children():
            self.book_table.delete(item)

        for book in books:
            availability = (
                "Available" if book.available
                else "Borrowed"
            )

            self.book_table.insert(
                "",
                "end",
                iid=book.isbn,
                values=(
                    book.isbn,
                    book.title,
                    book.author,
                    book.category,
                    book.publication_year,
                    availability
                )
            )

        stats = self.manager.get_statistics()

        self.total_label.config(
            text=f"Total Books: {stats['total']}"
        )

        self.available_label.config(
            text=f"Available: {stats['available']}"
        )

        self.borrowed_label.config(
            text=f"Borrowed: {stats['borrowed']}"
        )

    def add_book(self):
        """Open a window to add a new book."""

        window = tk.Toplevel(self.root)
        window.title("Add New Book")
        window.geometry("350x350")
        window.resizable(False, False)

        fields = [
            "ISBN",
            "Title",
            "Author",
            "Category",
            "Publication Year"
        ]

        entries = {}

        for field in fields:
            ttk.Label(
                window,
                text=field
            ).pack(pady=(8, 2))

            entry = ttk.Entry(window, width=35)
            entry.pack()

            entries[field] = entry

        def save_book():

            try:
                year = int(
                    entries["Publication Year"].get()
                )

                book = Book(
                    entries["ISBN"].get().strip(),
                    entries["Title"].get().strip(),
                    entries["Author"].get().strip(),
                    entries["Category"].get().strip(),
                    year
                )

                self.manager.add_book(book)

                self.refresh_books()

                messagebox.showinfo(
                    "Success",
                    "Book added successfully."
                )

                window.destroy()

            except (ValueError, Exception) as error:
                messagebox.showerror(
                    "Error",
                    str(error)
                )

        ttk.Button(
            window,
            text="Save Book",
            command=save_book
        ).pack(pady=15)

    def get_selected_isbn(self):
        """Get the ISBN of the selected book."""

        selection = self.book_table.selection()

        if not selection:
            messagebox.showwarning(
                "Selection Required",
                "Please select a book first."
            )
            return None

        return selection[0]

    def remove_book(self):

        isbn = self.get_selected_isbn()

        if isbn is None:
            return

        confirm = messagebox.askyesno(
            "Confirm Removal",
            "Are you sure you want to remove this book?"
        )

        if confirm:
            try:
                self.manager.remove_book(isbn)
                self.refresh_books()

                messagebox.showinfo(
                    "Success",
                    "Book removed successfully."
                )

            except ValueError as error:
                messagebox.showerror(
                    "Error", str(error)
                )

    def search_books(self):

        keyword = self.search_entry.get().strip()

        if not keyword:
            messagebox.showwarning(
                "Search",
                "Please enter a search term."
            )
            return

        results = self.manager.search_books(keyword)

        self.refresh_books(results)

        if not results:
            messagebox.showinfo(
                "Search",
                "No matching books found."
            )

    def sort_books(self):

        books = self.manager.get_all_books()

        sorted_books = merge_sort(books.copy())

        self.refresh_books(sorted_books)

    def borrow_book(self):

        isbn = self.get_selected_isbn()

        if isbn is None:
            return

        borrower = simpledialog.askstring(
            "Borrow Book",
            "Enter the borrower's name:"
        )

        if borrower is None:
            return

        try:
            self.manager.borrow_book(isbn, borrower)

            self.refresh_books()

            messagebox.showinfo(
                "Success",
                "Book borrowed successfully."
            )

        except ValueError as error:
            messagebox.showerror(
                "Error", str(error)
            )

    def return_book(self):

        isbn = self.get_selected_isbn()

        if isbn is None:
            return

        try:
            self.manager.return_book(isbn)

            self.refresh_books()

            messagebox.showinfo(
                "Success",
                "Book returned successfully."
            )

        except ValueError as error:
            messagebox.showerror(
                "Error", str(error)
            )
