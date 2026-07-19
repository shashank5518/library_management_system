import pytest

from my_project.library import Book, Library, Member


def test_borrow_book(
    library: Library, sample_member: Member, sample_book: Book
) -> None:
    library.add_book(sample_book)
    library.register_member(sample_member)
    library.borrow_book(sample_book.isbn, sample_member.id)
    member = library.search_member(sample_member.id)
    book = library.search_book(sample_book.isbn)
    assert book.available_copies == 3
    assert book.isbn in member.borrowed_books
    assert book.borrowed_count == 2


def test_borrow_unavailable_book(library: Library, sample_member: Member) -> None:
    book = Book("Python", "101", "Eddard", 5, 0)
    library.add_book(book)
    library.register_member(sample_member)
    with pytest.raises(ValueError):
        library.borrow_book(book.isbn, sample_member.id)
    assert book.available_copies == 0
    assert sample_member.borrowed_books == []


def test_borrow_missing_book(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    with pytest.raises(ValueError):
        library.borrow_book("101", sample_member.id)
    assert sample_member.borrowed_books == []
    assert len(library.books) == 0


def test_book_already_borrowed_by_member(library: Library, sample_book: Book) -> None:
    member = Member("xyz", 1234, "xyz@email.com", ["101"])
    library.add_book(sample_book)
    library.register_member(member)
    with pytest.raises(ValueError):
        library.borrow_book(sample_book.isbn, member.id)
    assert len(member.borrowed_books) == 1
    assert sample_book.available_copies == 4


def test_borrow_missing_member(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    with pytest.raises(KeyError):
        library.borrow_book(sample_book.isbn, 1234)
    assert sample_book.available_copies == 4


def test_return_book(library: Library, sample_book: Book) -> None:
    member = Member("abc", 1234, "abc@email.com", ["101"])
    library.add_book(sample_book)
    library.register_member(member)
    library.return_book(sample_book.isbn, member.id)
    book = library.search_book(sample_book.isbn)
    assert book.available_copies == 5
    assert len(member.borrowed_books) == 0


def test_return_book_not_borrowed(library: Library) -> None:
    member = Member("abc", 1234, "abc@email.com", ["111"])
    book = Book("abc", "101", "xyz", 5, 4)
    library.register_member(member)
    library.add_book(book)
    with pytest.raises(ValueError):
        library.return_book(book.isbn, member.id)
    assert member.borrowed_book_count == 1
    assert book.available_copies == 4
    assert book.isbn not in member.borrowed_books


def test_return_missing_book(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    member = library.search_member(sample_member.id)
    with pytest.raises(ValueError):
        library.return_book("101", member.id)
    assert sample_member.borrowed_books == []


def test_return_missing_member(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    book = library.search_book(sample_book.isbn)
    with pytest.raises(KeyError):
        library.return_book(book.isbn, 1234)
    assert book.available_copies == 4
