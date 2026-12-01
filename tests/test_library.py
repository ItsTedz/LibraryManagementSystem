import unittest

from models.book import Book
from algorithms.searching import linear_search, binary_search
from algorithms.sorting import merge_sort


class TestLibraryAlgorithms(unittest.TestCase):

    def setUp(self):
        self.books = [
            Book("111", "Python Basics", "John Smith", "Computing", 2022),
            Book("222", "Data Structures", "Sarah Jones", "Computing", 2023),
            Book("333", "Algorithms Explained", "Mark Brown", "Computing", 2024),
        ]

    def test_linear_search(self):
        results = linear_search(self.books, "Python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Python Basics")

    def test_linear_search_no_match(self):
        results = linear_search(self.books, "Nonexistent")
        self.assertEqual(results, [])

    def test_merge_sort(self):
        sorted_books = merge_sort(self.books)
        titles = [book.title for book in sorted_books]

        self.assertEqual(titles, [
            "Algorithms Explained",
            "Data Structures",
            "Python Basics"
        ])

    def test_binary_search_found(self):
        sorted_books = merge_sort(self.books)
        result = binary_search(sorted_books, "Python Basics")

        self.assertIsNotNone(result)
        self.assertEqual(result.title, "Python Basics")

    def test_binary_search_not_found(self):
        sorted_books = merge_sort(self.books)
        result = binary_search(sorted_books, "Unknown Book")

        self.assertIsNone(result)

    def test_large_dataset_sorting(self):
        books = [
            Book(
                str(i),
                f"Book {i:04d}",
                "Test Author",
                "Computing",
                2024
            )
            for i in range(1000000)
        ]

        sorted_books = merge_sort(books)

        self.assertEqual(len(sorted_books), 1000000)

        titles = [book.title for book in sorted_books]
        self.assertEqual(titles, sorted(titles))


if __name__ == "__main__":
    unittest.main()
