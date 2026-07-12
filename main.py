from my_project.library import Book, Library, Member


def main():
    library = Library()

    library.add_book(Book("Python", "101", "Eric", 5, 5))
    library.add_book(Book("FastAPI", "102", "Baron", 3, 3))
    library.add_book(Book("Redis", "103", "Red Woman", 5, 3))

    library.books.clear()

    print(library.books)

    library.load_books()
    print(library.books)

    library.register_member(Member("Shashank", 7532, "shashankg5518@gmail.com"))
    library.register_member(Member("Srishti", 5518, "srishtig618@gmail.com"))
    library.register_member(Member("Tarun", 1209, "tgarg05@gmail.com"))

    library.load_members()


if __name__ == "__main__":
    main()
