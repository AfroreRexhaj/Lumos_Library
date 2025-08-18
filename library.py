import os
import pickle
from book import LibraryBook

class LibraryManager:
    def __init__(self):
        self.collection = []

    def add_new_book(self, book_name, author_name):
        new_book = LibraryBook(book_name, author_name)
        self.collection.append(new_book)
        self._save_collection()
        print(f"Libri '{book_name}' nga {author_name} u shtua me sukses.")

    def lend_book(self, book_name, borrower):
        for item in self.collection:
            if item.name == book_name and item.borrowed_by is None:
                item.borrowed_by = borrower
                self._save_collection()
                print(f"Libri '{book_name}' iu dha {borrower}.")
                return
        print(f"Libri '{book_name}' nuk është i disponueshëm.")

    def receive_book(self, book_name):
        for item in self.collection:
            if item.name == book_name and item.borrowed_by is not None:
                print(f"Libri '{book_name}' u kthye nga {item.borrowed_by}.")
                item.borrowed_by = None
                self._save_collection()
                return
        print(f"Libri '{book_name}' nuk ishte i huazuar.")

    def display_books(self):
        if not self.collection:
            print("Nuk ka libra në bibliotekë.")
        else:
            for item in self.collection:
                print(item)

    def _save_collection(self):
        with open("library_data.pkl", "wb") as f:
            pickle.dump(self.collection, f)

    def load_collection(self):
        if os.path.exists("library_data.pkl"):
            with open("library_data.pkl", "rb") as f:
                self.collection = pickle.load(f)
