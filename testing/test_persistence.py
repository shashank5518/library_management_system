import json

import pytest

from my_project.library import Book, Library, Member


def test_save_books(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    library.save_books()
    assert library.books_file.exists()
    data = json.loads(library.books_file.read_text())
    assert len(data) == 1
    saved_book = data[0]
    assert saved_book["isbn"] == sample_book.isbn
    assert saved_book["title"] == sample_book.title
    assert saved_book["author"] == sample_book.author
    assert saved_book["total_copies"] == sample_book.total_copies
    assert saved_book["available_copies"] == sample_book.available_copies


def test_load_books(library: Library, sample_book: Book) -> None:
    library.add_book(sample_book)
    library.save_books()
    new_library = Library()
    new_library.books_file = library.books_file
    new_library.load_books()
    assert len(new_library.books) == 1
    loaded_book = new_library.books[sample_book.isbn]
    assert loaded_book.title == sample_book.title
    assert loaded_book.isbn == sample_book.isbn
    assert loaded_book.author == sample_book.author
    assert loaded_book.total_copies == sample_book.total_copies
    assert loaded_book.available_copies == sample_book.available_copies


def test_save_members(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    library.save_members()
    assert library.members_file.exists()
    data = json.loads(library.members_file.read_text())
    assert len(data) == 1
    saved_member = data[0]
    assert saved_member["name"] == sample_member.name
    assert saved_member["email"] == sample_member.email
    assert saved_member["id"] == sample_member.id
    assert saved_member["borrowed_books"] == sample_member.borrowed_books


def test_load_members(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    library.save_members()
    new_library = Library()
    new_library.members_file = library.members_file
    new_library.load_members()
    assert len(new_library.members) == 1
    loaded_member = new_library.members[sample_member.id]
    assert loaded_member.name == sample_member.name
    assert loaded_member.email == sample_member.email
    assert loaded_member.id == sample_member.id
    assert loaded_member.borrowed_books == sample_member.borrowed_books
