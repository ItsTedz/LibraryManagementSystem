# Test Plan – Library Management System

## 1. Introduction

The purpose of this test plan is to verify that the Library Management System works correctly and that its main features behave as expected. Testing includes manual testing through the graphical interface and automated testing using Python's unittest framework.

## 2. Testing Methods

### Manual Testing

Manual testing was carried out through the Tkinter graphical interface. This included adding, searching, sorting, borrowing, returning and removing books.

### Automated Testing

Automated tests were created using Python's unittest framework. These tests check searching, sorting, binary search and performance with larger datasets.

## 3. Manual Test Results

| Test | Expected Result | Actual Result |
|---|---|---|
| Add Book | Book is added successfully | Passed |
| Duplicate ISBN | Duplicate is rejected | Passed |
| Empty Fields | Invalid entry is rejected | Passed |
| Invalid Publication Year | Invalid year is rejected | Passed |
| Search Book | Matching books are displayed | Passed |
| Merge Sort | Books are sorted alphabetically | Passed |
| Borrow Book | Book becomes unavailable | Passed |
| Duplicate Borrowing | Second borrowing is prevented | Passed |
| Return Book | Book becomes available again | Passed |
| Invalid Return | Invalid return is rejected | Passed |
| Remove Book with Borrowing History | Deletion is prevented by database constraint | Expected restriction |
| Remove Book without Borrowing History | Book is removed | Passed |
| Database Persistence | Data remains after restarting the application | Passed |

## 4. Automated Test Results

Automated tests were carried out using Python's unittest framework.

The tests covered:

- Linear Search finding an existing book.
- Linear Search returning no result when no match exists.
- Merge Sort arranging books alphabetically.
- Binary Search finding an existing book.
- Binary Search returning no result when a book is not found.
- Sorting a large dataset containing 1,000,000 book records.

The latest recorded automated test run completed successfully, with all six tests passing.

## 5. Large Dataset Testing

The sorting implementation was tested using increasingly large datasets.

| Dataset Size | Recorded Test Suite Time |
|---|---:|
| 1,000 records | 0.003 seconds |
| 10,000 records | 0.029 seconds |
| 100,000 records | 0.273 seconds |
| 1,000,000 records | 3.376 seconds |

These figures represent the recorded total automated test execution time, rather than an isolated measurement of Merge Sort. They provide an indication of how the test suite behaved as the dataset increased.

## 6. Issues and Limitations

Removing a book that has borrowing history is prevented by the database's foreign key constraint. This protects historical loan records from being lost. This behaviour is intentional.

Binary Search is implemented and tested separately but is not currently connected to the graphical interface.

## 7. Conclusion

The manual and automated tests demonstrate that the main Library Management System features work as expected. All six automated tests passed in the latest recorded test run. Testing also identified the intended restriction on deleting books with borrowing history.