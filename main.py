from book import Book
from library import Library

def main():
    library = Library()

    while True:
        print("\n=== Système de Gestion de Bibliothèque ===")
        print("1. Ajouter un livre")
        print("2. Supprimer un livre")
        print("3. Rechercher un livre")
        print("4. Emprunter un livre")
        print("5. Retourner un livre")
        print("6. Afficher tous les livres")
        print("7. Quitter")

        choice = input("Choix: ")

        if choice == "1":
            id = input("ID: ").strip()
            title = input("Titre: ").strip()
            author = input("Auteur: ").strip()
            year = input("Année: ").strip()

            library.add_book(Book(id, title, author, year))
            print("Livre ajouté avec succès.")

        elif choice == "2":
            id = input("ID à supprimer: ").strip()
            library.remove_book(id)

        elif choice == "3":
            title = input("Titre à rechercher: ").strip()
            book = library.find_book(title)
            if book:
                print(book)
            else:
                print("Livre introuvable.")

        elif choice == "4":
            id = input("ID à emprunter: ").strip()
            library.borrow_book(id)

        elif choice == "5":
            id = input("ID à retourner: ").strip()
            library.return_book(id)

        elif choice == "6":
            library.display_books()
            input("\nAppuyez sur Entrée pour continuer...")

        elif choice == "7":
            break

if __name__ == "__main__":
    main()