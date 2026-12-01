# Library Management System

## Project Overview

The Library Management System is a Python application designed to help manage a collection of books. It provides a graphical user interface (GUI) that allows users to add, search, sort, borrow, return and remove books.

The application uses an SQLite database to store book information and borrowing records, allowing data to remain available after the application is closed.

## Features

- Add new books to the library.
- Search for books by title and author.
- Sort books alphabetically using Merge Sort.
- Borrow available books.
- Return borrowed books.
- Prevent duplicate borrowing.
- Remove books where database constraints allow deletion.
- Store book and loan information using SQLite.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| SQLite | Persistent data storage |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Source code hosting |

## Project Structure

- `main.py` – Starts the application.
- `models/` – Contains the Book and Loan classes.
- `managers/` – Handles library operations and database management.
- `algorithms/` – Contains searching and sorting algorithms.
- `gui/` – Contains the graphical user interface.
- `tests/` – Contains automated tests.
- `docs/` – Contains project documentation.
- `data/` – Used for database storage.

## How to Run the Application

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code or a terminal.
4. Run the following command:

python main.py

The graphical interface should open.

## Running the Tests

To run the automated tests, open a terminal in the project folder and enter:

python -m unittest discover -s tests -v

## Algorithms and Data Structures

The system uses Linear Search to find books by title and author. Merge Sort is used to arrange books alphabetically. Binary Search is implemented and tested separately.

A dictionary stores books using ISBN values as keys, while a list maintains the collection of book objects. SQLite tables provide persistent storage for books and loans.

## Testing

The project includes automated and manual testing covering searching, sorting, book management, borrowing, returning and database persistence