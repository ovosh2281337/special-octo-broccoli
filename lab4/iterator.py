class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.author} - {self.title}"


class BookIterator:
    def __init__(self, books):
        self.books = tuple(books)
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.books):
            raise StopIteration

        book = self.books[self.index]
        self.index += 1
        return book


class BookShelf:
    def __init__(self):
        self.books = []

    def addBook(self, book):
        self.books.append(book)

    def __iter__(self):
        return BookIterator(self.books)
