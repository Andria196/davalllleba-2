class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} - {self.author} ({self.year})"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        
        for b in self.books:
            if b.title == book.title and b.author == book.author and b.year == book.year:
                print("this book already exit in libraly.")
                return
        self.books.append(book)
        print(f"aded book: {book.title}")

    def remove_book(self, title):
        for b in self.books:
            if b.title == title:
                self.books.remove(b)
                print(f"book '{title}' deleted.")
                return
        print(f"book '{title}' cant found.")

    def list_books(self):
        if not self.books:
            print("libraly empy.")
        else:
            for b in self.books:
                print(b)