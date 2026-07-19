import pytest

from my_project.library import Library, Member


def test_register_member(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    assert len(library.members) == 1
    assert library.members[sample_member.id] == sample_member
    assert sample_member.id in library.members


def test_register_duplicate_members(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    duplicate_member = Member("Shashank", 7532, "5c4r@gmail.com")
    with pytest.raises(ValueError):
        library.register_member(duplicate_member)


def test_remove_members(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    library.remove_member(sample_member.id)
    assert len(library.members) == 0
    assert sample_member.id not in library.members


def test_remove_missing_member(library: Library) -> None:
    with pytest.raises(KeyError):
        library.remove_member(9999)


def test_remove_member_with_borrowed_books(library: Library) -> None:
    member_with_borrowed_books = Member("XYZ", 654321, "xyz@email.com", ["101", "102"])
    library.register_member(member_with_borrowed_books)
    with pytest.raises(ValueError):
        library.remove_member(member_with_borrowed_books.id)
    assert member_with_borrowed_books.id in library.members


def test_search_exisiting_member(library: Library, sample_member: Member) -> None:
    library.register_member(sample_member)
    member = library.search_member(sample_member.id)
    assert member == sample_member


def test_search_missing_member(library: Library) -> None:
    with pytest.raises(KeyError):
        library.search_member(1234)
