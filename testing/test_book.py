import pytest

from my_project.library import Book


def test_valid_book(sample_book: Book) -> None:
    assert sample_book.title == "Python"
    assert sample_book.isbn == "101"
    assert sample_book.author == "Eric"
    assert sample_book.total_copies == 5
    assert sample_book.available_copies == 4


@pytest.mark.parametrize(
    "title, isbn, author, total, available",
    [
        ("Pythonic", "102", "Ned", -1, 3),
        ("PostgreSQL", "103", "Corey", 3, -1),
        ("FastAPI", "104", "Cody", 3, 5),
    ],
)
def test_invalid_book(
    title: str,
    isbn: str,
    author: str,
    total: int,
    available: int,
) -> None:
    with pytest.raises(ValueError):
        Book(title, isbn, author, total, available)


def test_borrowed_count(sample_book: Book) -> None:
    assert sample_book.borrowed_count == 1


def test_borrowed_count_zero(sample_book: Book) -> None:
    book = Book("Python", "101", "Eric", 5, 5)
    assert book.borrowed_count == 0


@pytest.mark.parametrize(
    "available, expected",
    [
        (4, True),
        (0, False),
    ],
)
def test_is_available(
    available: int,
    expected: bool,
) -> None:
    book = Book(
        "Python",
        "101",
        "Eric",
        5,
        available,
    )
    assert book.is_available is expected


def test_is_available(sample_book: Book) -> None:
    assert sample_book.is_available is True


def test_is_available_false() -> None:
    book = Book("FastAPI", "104", "Cody", 3, 0)
    assert book.is_available is False
