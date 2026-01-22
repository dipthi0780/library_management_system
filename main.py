from database import init_db
from models import add_book, view_books, issue_book, return_book
from utils import menu

init_db()

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == '1':
        title = input("Book Title: ")
        author = input("Author: ")
        add_book(title, author)

    elif choice == '2':
        view_books()

    elif choice == '3':
        book_id = input("Book ID: ")
        user = input("User Name: ")
        issue_book(book_id, user)

    elif choice == '4':
        book_id = input("Book ID: ")
        return_book(book_id)

    elif choice == '5':
        print("👋 Exiting Library System")
        break

    else:
        print("❌ Invalid Choice")
