# 📚 Library Management System

A command-line **Library Management System** built in Python using object-oriented programming principles. The application allows librarians to manage books and members, perform borrowing and returning operations, and persist data using JSON files. The project includes a comprehensive unit test suite and follows modern Python development practices.

---

## ✨ Features

### 📖 Book Management
- Add new books
- Remove books
- Search books by ISBN
- Track total and available copies

### 👤 Member Management
- Register new members
- Remove members
- Search members by ID
- Track borrowed books

### 🔄 Borrowing & Returning
- Borrow available books
- Return borrowed books
- Prevent duplicate borrowing
- Prevent borrowing unavailable books
- Prevent removing borrowed books or members with active loans

### 💾 Persistence
- Save books to JSON
- Load books from JSON
- Save members to JSON
- Load members from JSON

### ✅ Testing
- Comprehensive test suite using **pytest**
- Fixtures with `conftest.py`
- Persistence tests using temporary files
- Validation and edge-case testing

---

# 🛠️ Tech Stack

- Python 3.13
- Pytest
- Ruff
- Black
- MyPy
- JSON
- pathlib
- dataclasses

---

# 📂 Project Structure

```text
my_project/
│
├── data/
│   ├── books.json
│   └── members.json
│
├── tests/
│   ├── conftest.py
│   ├── test_book.py
│   ├── test_member.py
│   ├── test_library_books.py
│   ├── test_library_members.py
│   ├── test_library_borrow_return.py
│   └── test_persistence.py
│
├── library.py
├── main.py
├── pyproject.toml
├── README.md
└── .gitignore
```

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/shashank5518/library-management-system.git

cd library-management-system
```

Create a virtual environment (recommended):

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

```bash
python main.py
```

---

# 🧪 Running Tests

Run all tests:

```bash
python -m pytest
```

Run with verbose output:

```bash
python -m pytest -v
```

Run with coverage:

```bash
python -m pytest --cov=library --cov-report=term-missing
```

Generate HTML coverage report:

```bash
python -m pytest --cov=library --cov-report=html
```

---

# 🔍 Code Quality

Run Ruff:

```bash
ruff check .
```

Format code with Black:

```bash
black .
```

Run static type checking with MyPy:

```bash
mypy .
```

---

# 🧱 Design

The project follows an object-oriented design consisting of three primary classes:

- **Book** – Represents a library book.
- **Member** – Represents a registered library member.
- **Library** – Handles all business logic including book/member management, borrowing, returning, and persistence.

---

# 📈 Future Improvements

- SQLite/PostgreSQL database support
- FastAPI REST API
- Authentication and authorization
- Docker support
- Logging with Python's `logging` module
- CI/CD with GitHub Actions
- Web interface

---

# 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Shashank Garg**

If you found this project useful, consider giving it a ⭐ on GitHub!