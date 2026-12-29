import pytest
from src.main import User, Student, Teacher, Book, Author, Loan, Library
from src.main import UserNotLoanOwnerError, LoanDoesNotExistError, LoanAlreadyClosedError, BookLimitError, BookWithOpenLoanError
from datetime import datetime, date

@pytest.fixture
def library():
    return Library()

@pytest.fixture
def author():
    author1 = Author("Antoine", "de Saint-Exupéry", date(1900, 6, 29))
    return author1

@pytest.fixture
def student():
    student1 = Student("Ana", "Pérez", date(2003, 5, 14), "099111222", "ana@mail.com", "Montevideo", "Calle 1")
    return student1

@pytest.fixture
def teacher():
    teacher1 = Teacher("Carla", "Suárez", date(1980, 3, 21), "099555666", "carla@mail.com", "Montevideo", "Calle 3")
    return teacher1

@pytest.fixture
def book(author):
    book1 = Book("Libro 4", "Ensayo", 1, "Editorial X", author)

    return book1

@pytest.fixture
def loan(teacher, book, library):
    loan = library.register_loan(teacher, book)

    return loan

def test_empty_lib(library):
    assert library.loans == []

def test_user_create():
    with pytest.raises(TypeError):
        User("Beto", "Gómez", date(2002, 9, 2), "099333444", "beto@mail.com", "Canelones", "Calle 2")  # type: ignore

def test_student_create(student):
    assert student.book_limit == 3

def test_teacher_create(teacher):
    assert teacher.book_limit == 5

def test_create_author(author):
    assert author.name == "Antoine"

def test_create_book(book, author):
    assert book.author is author

def test_student_create_loan(library, student, book):
    loan = library.register_loan(student, book)

    assert isinstance(loan, Loan) and loan.user is student and loan.book is book

def test_user_close_loan(library, loan, teacher):
    result = library.close_loan(loan, teacher)

    assert result and loan.return_date is not None

def test_user_not_owner_close_loan(library, loan, student):
    with pytest.raises(UserNotLoanOwnerError):
        library.close_loan(loan, student)

    assert loan.loan_is_active()

@pytest.mark.skip(reason="pendiente")
def test_student_create_loan_with_limit():
    pass

@pytest.mark.skip(reason="pendiente")
def test_teacher_create_loan_with_limit():
    pass