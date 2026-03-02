from library import Library
from book import Book

def test():
    lib = Library()
    b = Book("1", "T1", "A1", "2021")
    lib.add_book(b)
    print("Listing books:")
    lib.display_books()
    
    print("\nSearching for T1:")
    res = lib.find_book("T1")
    if res:
        print(f"Found: {res}")
    else:
        print("Not found")

if __name__ == "__main__":
    test()
