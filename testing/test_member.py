import pytest

from my_project.library import Member


def test_valid_member(sample_member: Member) -> None:
    assert sample_member.name == "Shashank"
    assert sample_member.id == 7532
    assert sample_member.email == "abc@gmail.com"


@pytest.mark.parametrize(
    "email",
    [
        "abc@gmailcom",
        "abcgmail.com",
        "abcgmailcom",
    ],
)
def test_invalid_email(email: str) -> None:
    with pytest.raises(ValueError):
        Member("Shashank", 7532, email)


def test_borrowed_book_count_empty(sample_member: Member) -> None:
    assert sample_member.borrowed_books == []
    assert sample_member.borrowed_book_count == 0


def test_borrowed_book_count_non_empty() -> None:
    member = Member("Shashank", 7532, "abc@gmail.com", ["101", "102"])
    assert member.borrowed_book_count == 2


def test_separate_book_list() -> None:
    member1 = Member("A", 1, "a@gmail.com")
    member2 = Member("B", 2, "b@gmail.com")
    member1.borrowed_books.append("101")

    assert member1.borrowed_books == ["101"]
    assert member2.borrowed_books == []
