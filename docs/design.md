# System Design – Library Management System

## 1. System Overview

The Library Management System is developed using Python. It provides a graphical user interface (GUI) that allows users to manage books and borrowing records. The system uses SQLite to store information permanently, so data is retained when the application is closed.

## 2. System Architecture

The application is organised into separate modules to make the code easier to maintain and understand.

- Models: Define the Book and Loan objects.
- Managers: Handle library operations and database communication.
- Algorithms: Contain searching and sorting methods.
- GUI: Provides the interface through which users interact with the system.
- Tests: Contain automated tests used to check the functionality of the application.

## 3. Data Structures

The system uses a Python dictionary to store books using their ISBN as a key. This allows efficient average-case lookup by ISBN, approximately O(1).

A Python list stores the collection of book objects. This makes it possible to display, search and sort books. Searching through the list requires O(n) time in the worst case.

SQLite tables store book details and borrowing records permanently.

## 4. Algorithms

The system uses Linear Search to find books by title and author. This algorithm checks each book until a match is found, giving it a worst-case time complexity of O(n).

Merge Sort is used to arrange books alphabetically. Its time complexity is O(n log n), making it suitable for sorting larger collections.

Binary Search is also implemented and tested separately. It requires sorted data and has a time complexity of O(log n). It is not currently connected to the graphical interface.

## 5. Database Design

The SQLite database contains two main tables:

- Books: Stores ISBN, title, author, category, publication year and availability.
- Loans: Stores loan ID, ISBN, borrower name, borrowing date, due date and return date.

The ISBN in the Loans table references the Books table. This relationship helps maintain data consistency and prevents a book with borrowing history from being deleted.

## 6. User Interface

The application uses Tkinter to provide a graphical interface. Users can add, search, sort, borrow, return and remove books through the available controls.

## 7. Design Considerations

The project separates its functionality into modules to improve organisation and maintainability. SQLite provides persistent storage, while automated and manual testing help identify errors and verify that the main features work as expected.