def linear_search(books, keyword):
    """
    Search books by partial title or author.

    Time complexity:
    Best: O(1)
    Average: O(n)
    Worst: O(n)
    """

    keyword = keyword.lower().strip()
    results = []

    for book in books:
        if (keyword in book.title.lower()
                or keyword in book.author.lower()):
            results.append(book)

    return results


def binary_search(books, target):
    """
    Find a book by exact title using binary search.

    IMPORTANT: Books must already be sorted
    alphabetically by title.

    Time complexity:
    Best: O(1)
    Average: O(log n)
    Worst: O(log n)
    """

    low = 0
    high = len(books) - 1

    target = target.lower().strip()

    while low <= high:

        middle = (low + high) // 2

        current_title = books[middle].title.lower()

        if current_title == target:
            return books[middle]

        elif current_title < target:
            low = middle + 1

        else:
            high = middle - 1

    return None
