import json
import logging
from dataclasses import asdict, dataclass, field
from pathlib import Path

logging.basicConfig(
    filename="D:/Python/my_project/process_log.txt",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


@dataclass
class Book:
    title: str
    isbn: str
    author: str
    total_copies: int
    available_copies: int

    def __post_init__(self) -> None:
        if self.total_copies < 0:
            logging.error(f"Total Copies({self.total_copies}) < 0, Value Error Raised")
            raise ValueError("Total copies cannot be less than zero")
        if self.available_copies < 0:
            logging.error(
                f"Available Copies({self.available_copies}) < 0, Value Error Raised"
            )
            raise ValueError("Available copies cannot be less than zero")
        if self.total_copies < self.available_copies:
            logging.error(
                f"Available Copies({self.available_copies}) > Total Copies({self.total_copies}), Value Error Raised"
            )
            raise ValueError("Total copies cannot be less than available copies")

    @property
    def is_available(self) -> bool:
        return self.available_copies > 0

    @property
    def borrowed_count(self) -> int:
        return self.total_copies - self.available_copies


@dataclass
class Member:
    name: str
    id: int
    email: str
    borrowed_books: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if "@" not in self.email or "." not in self.email:
            logging.error(
                f"Invalid Email Address ({self.email}) Added, Value Error Raised"
            )
            raise ValueError("Invalid email address, please check and try again")

    @property
    def borrowed_book_count(self) -> int:
        return len(self.borrowed_books)


class Library:

    def __init__(self) -> None:
        self.members: dict[int, Member] = {}
        self.books: dict[str, Book] = {}

        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        self.books_file = self.data_dir / "books.json"
        self.members_file = self.data_dir / "members.json"

    def save_books(self) -> None:
        books_data = [asdict(book) for book in self.books.values()]
        try:
            with self.books_file.open("w", encoding="utf-8") as file:
                json.dump(books_data, file, indent=4)
            logging.info("Books saved successfully")
        except OSError as e:
            logging.error(f"Failed to save books: {e}")
            raise

    def save_members(self) -> None:
        members_data = [asdict(member) for member in self.members.values()]
        try:
            with self.members_file.open("w", encoding="utf-8") as file:
                json.dump(members_data, file, indent=4)
            logging.info("Members saved successfully")
        except OSError as e:
            logging.error(f"Failed to save members: {e}")
            raise

    def add_book(self, book: Book) -> None:
        if book.isbn not in self.books:
            self.books[book.isbn] = book
            self.save_books()
        else:
            existing_book = self.books[book.isbn]
            if book.total_copies < 0 or book.available_copies < 0:
                logging.error("Negative Copies Added, Value Error Raised")
                raise ValueError("Cannot add negative copies to existing book")
            existing_book.total_copies += book.total_copies
            existing_book.available_copies += book.available_copies
            self.save_books()
            logging.info(f"Book ({book.title}) Added")

    def remove_book(self, isbn: str) -> None:
        try:
            book = self.books[isbn]
        except KeyError as e:
            logging.error(f"{isbn} Not Found, Key Error Raised")
            raise KeyError(f"{isbn} Not found") from e
        else:
            if book.borrowed_count > 0:
                logging.error(f"Cannot remove {book.isbn}, copies are borrowed")
                raise ValueError("Cannot remove if copies are borrowed")
            self.books.pop(isbn)
            self.save_books()
            logging.info(f"Removed book {isbn}")

    def search_book(self, isbn: str) -> Book:
        if isbn not in self.books:
            logging.error(f"Book {isbn} does not exist")
            raise ValueError(f"Book {isbn} Not Found")
        logging.info(f"Book {isbn} search succesful")
        return self.books[isbn]

    def register_member(self, member: Member) -> None:
        if member.id not in self.members:
            self.members[member.id] = member
            self.save_members()
            logging.info(f"Member {member.id} added")
        else:
            logging.error(f"Member {member.id} already exists")
            raise ValueError("Member Already Exists")

    def remove_member(self, id: int) -> None:
        try:
            member = self.members[id]
        except KeyError as e:
            logging.error(f"Member {id} does not exist")
            raise KeyError(f"Member {id} not found") from e
        if member.borrowed_book_count > 0:
            logging.error(f"Cannot remove {member.id}, pending returns")
            raise ValueError(f"{member.id} has pending returns")
        removed_member = self.members.pop(id)
        self.save_members()
        logging.info(f"Removed member {removed_member.id}")

    def search_member(self, id: int) -> Member:
        if id not in self.members:
            logging.error(f"Member with {id} does not exist")
            raise KeyError("Member does not exist")
        logging.info(f"Member {id} search successful")
        return self.members[id]

    def borrow_book(self, isbn: str, id: int) -> None:
        member = self.search_member(id)
        book = self.search_book(isbn)

        if not book.is_available:
            logging.error(f"{isbn} is not available to borrow")
            raise ValueError("Book not available")
        if isbn in member.borrowed_books:
            logging.error(f"{isbn} is already borrowed by {id}")
            raise ValueError(f"Cannot lend {isbn} again")
        book.available_copies -= 1
        member.borrowed_books.append(isbn)
        logging.info(f"{book.title} lent to {member.id}")

    def return_book(self, isbn: str, id: int) -> None:
        member = self.search_member(id)
        book = self.search_book(isbn)

        if isbn not in member.borrowed_books:
            logging.error(f"{isbn} was not borrowed by {id}")
            raise ValueError(f"{isbn} was never borrowed by {id}")
        book.available_copies += 1
        member.borrowed_books.remove(isbn)
        logging.info(f"{isbn} was returned by {id}")

    def load_books(self) -> None:
        if not self.books_file.exists():
            logging.info("books.json does not exist, empty library")
            return
        try:
            with self.books_file.open("r", encoding="utf-8") as file:
                try:
                    books_data = json.load(file)
                except json.JSONDecodeError:
                    books_data = []
            self.books = {
                book_dict["isbn"]: Book(**book_dict) for book_dict in books_data
            }
            logging.info("Books loaded successfully")
        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in books_file: {e}")
            raise
        except OSError as e:
            logging.error(f"Failed to load books: {e}")
            raise

    def load_members(self) -> None:
        if not self.members_file.exists():
            logging.info("members.json does not exist, no customers")
            return
        try:
            with self.members_file.open("r", encoding="utf-8") as file:
                try:
                    members_data = json.load(file)
                except json.JSONDecodeError:
                    members_data = []
            self.members = {
                member_dict["id"]: Member(**member_dict) for member_dict in members_data
            }
            logging.info("Members loaded successfully")
        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in members_file: {e}")
            raise
        except OSError as e:
            logging.error(f"Failed to load members: {e}")
            raise

    def load_library(self) -> None:
        self.load_books()
        self.load_members()

    def save_library(self) -> None:
        self.save_books()
        self.save_members()
