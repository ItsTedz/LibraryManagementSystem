def merge_sort(books):
    """
    Sort books alphabetically by title
    using the Merge Sort algorithm.

    Time complexity:
    Best: O(n log n)
    Average: O(n log n)
    Worst: O(n log n)

    Auxiliary space: O(n)
    """

    if len(books) <= 1:
        return books

    middle = len(books) // 2

    left_half = merge_sort(books[:middle])
    right_half = merge_sort(books[middle:])

    return merge(left_half, right_half)


def merge(left, right):
    """Combine two sorted lists into one sorted list."""

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i].title.lower() <= right[j].title.lower():
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
