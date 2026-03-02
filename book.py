class Book:
    def __init__(self, id, title, author, year):
        self.id = id
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def __str__(self):
        status = "Disponible" if self.available else "Emprunté"
        return f"{self.id} | {self.title} | {self.author} | {self.year} | {status}"

    def __repr__(self):
        return self.__str__()

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        if not self.available:
            self.available = True
            return True
        return False