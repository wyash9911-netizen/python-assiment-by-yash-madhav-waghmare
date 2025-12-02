#Name - yash madhav waghmare
#Rollno. - 2501060073
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)
# Library Manager Package
class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status  # "available" or "issued"

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Status: {self.status}"

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def issue(self):
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self):
        self.status = "available"

    def is_available(self):
        return self.status == "available"
    import json
import logging
from pathlib import Path
from .book import Book

class LibraryInventory:
    def __init__(self, filename="library.json"):
        self.books = []
        self.filename = Path(filename)
        self.load_from_file()

    def add_book(self, book):
        self.books.append(book)
        logging.info(f"Added book: {book.title}")

    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def display_all(self):
        if not self.books:
            print("No books in the inventory.")
        else:
            for book in self.books:
                print(book)

    def save_to_file(self):
        try:
            data = [book.to_dict() for book in self.books]
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
            logging.info("Library data saved to file.")
        except Exception as e:
            logging.error(f"Error saving to file: {e}")
        finally:
            pass  # Could add cleanup if needed

    def load_from_file(self):
        try:
            if self.filename.exists():
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                self.books = [Book(**item) for item in data]
                logging.info("Library data loaded from file.")
            else:
                logging.info("No existing file found; starting with empty inventory.")
        except json.JSONDecodeError:
            logging.error("Corrupted JSON file; starting with empty inventory.")
            self.books = []
        except Exception as e:
            logging.error(f"Error loading from file: {e}")
            self.books = []
        finally:
            pass  # Could add cleanup if needed
        import logging
from library_manager.inventory import LibraryInventory
from library_manager.book import Book

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    inventory = LibraryInventory()
    
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book")
        print("6. Exit")
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice == "1":
                title = input("Enter title: ").strip()
                author = input("Enter author: ").strip()
                isbn = input("Enter ISBN: ").strip()
                if title and author and isbn:
                    book = Book(title, author, isbn)
                    inventory.add_book(book)
                    inventory.save_to_file()
                else:
                    print("All fields are required.")
            elif choice == "2":
                isbn = input("Enter ISBN to issue: ").strip()
                book = inventory.search_by_isbn(isbn)
                if book and book.issue():
                    print(f"Book '{book.title}' issued.")
                    inventory.save_to_file()
                else:
                    print("Book not found or already issued.")
            elif choice == "3":
                isbn = input("Enter ISBN to return: ").strip()
                book = inventory.search_by_isbn(isbn)
                if book:
                    book.return_book()
                    print(f"Book '{book.title}' returned.")
                    inventory.save_to_file()
                else:
                    print("Book not found.")
            elif choice == "4":
                inventory.display_all()
            elif choice == "5":
                search_type = input("Search by (1) Title or (2) ISBN: ").strip()
                if search_type == "1":
                    title = input("Enter title: ").strip()
                    results = inventory.search_by_title(title)
                    if results:
                        for book in results:
                            print(book)
                    else:
                        print("No books found.")
                elif search_type == "2":
                    isbn = input("Enter ISBN: ").strip()
                    book = inventory.search_by_isbn(isbn)
                    if book:
                        print(book)
                    else:
                        print("Book not found.")
                else:
                    print("Invalid search type.")
            elif choice == "6":
                inventory.save_to_file()
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please enter 1-6.")
        except Exception as e:
            logging.error(f"An error occurred: {e}")
            print("An error occurred. Please try again.")

if __name__ == "__main__":
    main()
    import unittest
from library_manager.book import Book
from library_manager.inventory import LibraryInventory
import tempfile
import os

class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.book = Book("Test Title", "Test Author", "1234567890")
        self.inventory = LibraryInventory()

    def test_book_creation(self):
        self.assertEqual(self.book.title, "Test Title")
        self.assertEqual(self.book.author, "Test Author")
        self.assertEqual(self.book.isbn, "1234567890")
        self.assertEqual(self.book.status, "available")

    def test_book_issue_and_return(self):
        self.assertTrue(self.book.is_available())
        self.assertTrue(self.book.issue())
        self.assertFalse(self.book.is_available())
        self.book.return_book()
        self.assertTrue(self.book.is_available())

    def test_inventory_add_and_search(self):
        self.inventory.add_book(self.book)
        results = self.inventory.search_by_title("Test")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Test Title")
        found_book = self.inventory.search_by_isbn("1234567890")
        self.assertIsNotNone(found_book)
        self.assertEqual(found_book.title, "Test Title")

    def test_file_operations(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_file = os.path.join(temp_dir, "test.json")
            inv = LibraryInventory(temp_file)
            inv.add_book(self.book)
            inv.save_to_file()
            new_inv = LibraryInventory(temp_file)
            self.assertEqual(len(new_inv.books), 1)
            self.assertEqual(new_inv.books[0].title, "Test Title")

if __name__ == "__main__":
    unittest.main()
    
    
    
    # Library Management System

A simple command-line library management system built with Python.

## Features
- Add, issue, and return books.
- Search by title or ISBN.
- View all books.
- Persistent storage using JSON.
- Logging and error handling.

## Installation
1. Clone or download the project.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the CLI: `python cli/main.py`

## Usage
Follow the on-screen menu to manage the library.

## Testing
Run tests with: `python -m unittest tests/test_library.py`