from book import Book
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("le livre est ajoute")

    def remove_book(self, id):
        for book in self.books:
            if book.id == id:
                self.books.remove(book)
                print("Livre supprimé.")
                return
        print("Livre introuvable.")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, id):
        for book in self.books:
            if book.id == id:
                if book.borrow():
                    print("Livre emprunté avec succès.")
                else:
                    print("Livre déjà emprunté.")
                return
        print("Livre introuvable.")

    def return_book(self, id):
        for book in self.books:
            if book.id == id:
                if book.return_book():
                    print("Livre retourné avec succès.")
                else:
                    print("Ce livre n'était pas emprunté.")
                return
        print("Livre introuvable.")

    def display_books(self):
        if not self.books:
            print("Aucun livre.")
            return
        for book in self.books:
            print(book)