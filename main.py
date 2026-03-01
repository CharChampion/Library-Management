# Write a program to create a menu-driven Library Management System that can do these four tasks:
# - display a book, lend or return a book and add a book.
# Make use of OOPs concepts, loops and conditional statements wherever required.

print("Welcome to the library. Press 1 to display a book, press 2 to add a book, 3 to return a book, and 4 to lend a book.")

class library:
    def __init__(self, list, name):
        self.booklist = list
        self.name = name

    def displaying(self):
        print(self.booklist)
    
    def adding(self, book):
        self.booklist.append(book)
    
    def returning(self):
        print(self.booklist)
    
    def lending(self, any):
        self.booklist.pop(any)
    
books = library(["book1", "Python", "language"], "Charvik library")
choice = int(input("Enter a choice: "))
if choice == 1:
    books.displaying()
elif choice == 2:
    b = input("Enter the book you want to add: ")
    books.adding(b)
    books.displaying()
elif choice == 3:
    books.returning()
else:
    books.displaying()
    any = int(input("Give the number of the book you want lent out to you, but subtracted by 1: "))
    books.lending(any)
    books.displaying()