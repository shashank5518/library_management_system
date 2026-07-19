import pytest

from my_project.library import Book, Library


def test_add_book(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    assert sample_book.isbn in library.books
    assert library.books[sample_book.isbn] == sample_book
    assert len(library.books) == 1


def test_add_duplicate_book(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    second_book = Book("Pythonic", "101", "Ed", 3, 2)
    library.add_book(second_book)
    assert len(library.books) == 1
    book = library.books["101"]
    assert book.title == "Python"
    assert book.author == "Eric"


def test_remove_book(library: Library) -> None:
    sample_book = Book("Python", "1010", "Ed", 5, 5)
    library.add_book(sample_book)
    library.remove_book(sample_book.isbn)
    assert sample_book.isbn not in library.books
    assert len(library.books) == 0


def test_remove_missing_book(library: Library) -> None:
    with pytest.raises(KeyError):
        library.remove_book("104")


def test_remove_borrowed_book(library: Library, sample_book: Book) -> None:
    with pytest.raises(KeyError):
        library.remove_book(sample_book.isbn)


def test_search_existing_book(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    book = library.search_book(sample_book.isbn)
    assert book == sample_book


def test_search_missing_book(library: Library) -> None:
    with pytest.raises(ValueError):
        library.search_book("104")
