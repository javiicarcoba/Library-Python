from abc import ABC,abstractmethod
from datetime import datetime,date

class LoanAlreadyClosedError(Exception):
    pass

class LoanDoesNotExistError(Exception):
    pass

class BookLimitError(Exception):
    pass

class BookWithOpenLoanError(Exception):
    pass

class UserNotLoanOwnerError(Exception):
    pass

class User(ABC):
    def __init__(self, name, last_name, birth_date, phone_number, email, location, address):
        self.name = name
        self.last_name = last_name
        self.birth_date = birth_date
        self.phone_number = phone_number
        self.email = email
        self.location = location
        self.address = address

    @property
    @abstractmethod
    def book_limit(self) -> int:
        pass

class Student(User):
    @property
    def book_limit(self):
        return 3


class Teacher(User):
    @property
    def book_limit(self):
        return 5

class Author():
    def __init__(self, name, last_name, birth_date):
        self.name = name
        self.last_name = last_name
        self.birth_date = birth_date

class Book():
    def __init__(self, title, genre, edition, publisher, author):
        self.title = title
        self.genre = genre
        self.edition = edition
        self.publisher = publisher
        self.author = author

class Loan():
    def __init__(self, user, book):
        self.user = user
        self.book = book
        self.rent_date = datetime.today()
        self.return_date = None

    def loan_is_active(self):
        return self.return_date is None

    def close_loan(self):
        if self.loan_is_active():
            self.return_date = datetime.today()
        else:
            raise LoanAlreadyClosedError("El prestamo ya esta cerrado")

        return True

class Library():
    def __init__(self):
        self.loans = []

    def check_open_loan(self, loan):
        return loan.loan_is_active()

    def has_reached_limit(self, user):
        active_loans_user = 0
        limit = user.book_limit

        for loan in self.loans:
            if loan.user is user and self.check_open_loan(loan):
                active_loans_user += 1

        return active_loans_user >= limit

    def register_loan(self, user, book):
        for loan in self.loans:
            if loan.book is book and self.check_open_loan(loan):
                raise BookWithOpenLoanError("Libro ya prestado")

        if self.has_reached_limit(user):
            raise BookLimitError("El usuario ya cuenta con el maximo de prestamos activos")
        
        new_loan = Loan(user, book)
        self.loans.append(new_loan)
            
        return new_loan

    def close_loan(self, loan, user):
        if loan not in self.loans:
            raise LoanDoesNotExistError("El prestamo que quieres cerrar no existe")
        
        if user is not loan.user:
            raise UserNotLoanOwnerError("El dueño es el unico que puede cerrar el prestamo")
            
        return loan.close_loan()       

# ---------- DATOS ----------
library = Library()

ana = Student("Ana", "Pérez", date(2003, 5, 14), "099111222", "ana@mail.com", "Montevideo", "Calle 1")
beto = Student("Beto", "Gómez", date(2002, 9, 2), "099333444", "beto@mail.com", "Canelones", "Calle 2")
carla = Teacher("Carla", "Suárez", date(1980, 3, 21), "099555666", "carla@mail.com", "Montevideo", "Calle 3")

autor1 = Author("Antoine", "de Saint-Exupéry", date(1900, 6, 29))
autor2 = Author("Gabriel", "García Márquez", date(1927, 3, 6))

principito_1 = Book("El principito", "Novela", 1, "Gallimard", autor1)
principito_2 = Book("El principito", "Novela", 1, "Gallimard", autor1)  # otra copia
cien_anios   = Book("Cien años de soledad", "Novela", 1, "Sudamericana", autor2)
libro_4 = Book("Libro 4", "Ensayo", 1, "Editorial X", autor2)
libro_5 = Book("Libro 5", "Ensayo", 1, "Editorial X", autor2)
libro_6 = Book("Libro 6", "Ensayo", 1, "Editorial X", autor2)
libro_7 = Book("Libro 7", "Ensayo", 1, "Editorial X", autor2)
libro_8 = Book("Libro 8", "Ensayo", 1, "Editorial X", autor2)
