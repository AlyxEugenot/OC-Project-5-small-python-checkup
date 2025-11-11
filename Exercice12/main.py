class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self) -> str:
        return f"{self.title} - {self.author} ({self.year})"


class Library:
    def __init__(self):
        self.books = []
        self.borrow_books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book_title):
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                return

    def borrow_book(self, book_title):
        for book in self.books:
            if book.title == book_title:
                self.books.remove(book)
                self.borrow_books.append(book)
                return

    def return_book(self, book_title):
        for book in self.borrow_books:
            if book.title == book_title:
                self.books.append(book)
                self.borrow_books.remove(book)
                return

    def available_books(self):
        return self.books

    def borrowed_books(self):
        return self.borrow_books


bib = Library()
bib.add_book(Book("btitle1", "auth1", 1995))
bib.add_book(Book("btitle2", "auth2", 2000))
bib.add_book(Book("btitle3", "auth3", 2200))
print(f"available: {bib.available_books()}")
bib.borrow_book("btitle2")
bib.remove_book("btitle3")
print(f"available: {bib.available_books()}")
print(f"borrowed: {bib.borrowed_books()}")
bib.borrow_book("btitle1")
bib.return_book("btitle2")
print(f"available: {bib.available_books()}")
print(f"borrowed: {bib.borrowed_books()}")
