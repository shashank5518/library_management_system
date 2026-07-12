import pytest

from my_project.library import Book, Library, Member


@pytest.fixture
def library():
    return Library()


@pytest.fixture
def sample_book():
    return Book("Python", "101", "Eric", 5, 4)


@pytest.fixture
def sample_member():
    return Member(
        "Shashank",
        7532,
        "abc@gmail.com",
    )


@pytest.fixture
def library(tmp_path):
    lib = Library()
    lib.data_dir = tmp_path
    lib.books_file = tmp_path / "books.json"
    lib.members_file = tmp_path / "members.json"
    return lib
