class Item:
    """Class induk untuk semua koleksi perpustakaan."""

    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self._borrower = None  # encapsulation: hanya diubah lewat method

    @property
    def is_available(self):
        return self._borrower is None

    def borrow(self, name):
        if not self.is_available:
            raise ValueError("Buku sedang dipinjam")
        self._borrower = name

    def give_back(self):
        if self.is_available:
            raise ValueError("Buku tidak sedang dipinjam")
        self._borrower = None

    def to_dict(self):
        return {
            "id": self.item_id,
            "title": self.title,
            "available": self.is_available,
            "borrower": self._borrower,
        }


class Book(Item):
    """Inheritance: Book mewarisi Item."""

    def __init__(self, item_id, title, author, year):
        super().__init__(item_id, title)
        self.author = author
        self.year = year

    def to_dict(self):  # polymorphism (method overriding)
        data = super().to_dict()
        data.update({"author": self.author, "year": self.year})
        return data


class Library:
    """Mengelola data sementara dengan dictionary {id: Book}."""

    def __init__(self):
        self._books = {}
        self._next_id = 1

    def add(self, title, author, year):
        book = Book(self._next_id, title, author, year)
        self._books[book.item_id] = book
        self._next_id += 1
        return book

    def all(self, only_available=False):
        result = []  # list
        for book in self._books.values():
            if only_available and not book.is_available:
                continue
            result.append(book)
        return result

    def get(self, book_id):
        if book_id not in self._books:
            raise KeyError("Buku tidak ditemukan")
        return self._books[book_id]

    def delete(self, book_id):
        book = self.get(book_id)
        if not book.is_available:
            raise ValueError("Buku yang sedang dipinjam tidak bisa dihapus")
        del self._books[book_id]
