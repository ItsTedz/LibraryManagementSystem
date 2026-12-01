class Book:
    def __init__(self, isbn, title, author, category, publication_year):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.category = category
        self.publication_year = publication_year
        self.available = True

    def __str__(self):
        return f"{self.title} by {self.author}"
