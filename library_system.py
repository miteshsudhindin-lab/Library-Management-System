import sqlite3
from datetime import datetime

class LibraryDatabase:
    def __init__(self, db_name="library.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.add_dummy_data()

    def create_tables(self):
        """Creates the database structure (Books, Students, and Issue Records)."""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS Books (
                book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                is_available INTEGER DEFAULT 1
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS Students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS Issue_Records (
                issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER,
                student_id INTEGER,
                issue_date TEXT,
                return_date TEXT,
                FOREIGN KEY (book_id) REFERENCES Books(book_id),
                FOREIGN KEY (student_id) REFERENCES Students(student_id)
            )
        ''')
        self.conn.commit()

    def add_dummy_data(self):
        """Pre-populates sample data for testing."""
        self.cursor.execute("SELECT COUNT(*) FROM Books")
        if self.cursor.fetchone()[0] == 0:
            dummy_books = [
                ("Python Crash Course", "Eric Matthes"),
                ("Introduction to Machine Learning", "Andreas Müller"),
                ("Data Science from Scratch", "Joel Grus")
            ]
            self.cursor.executemany("INSERT INTO Books (title, author) VALUES (?, ?)", dummy_books)
            
            dummy_students = [
                ("Rahul Sharma", "rahul@email.com"),
                ("Priya Patel", "priya@email.com")
            ]
            self.cursor.executemany("INSERT INTO Students (name, email) VALUES (?, ?)", dummy_students)
            self.conn.commit()
            print("✨ System initialized with sample data!")

    
    def add_book(self, title, author):
        """Inserts a new book into the database[cite: 98]."""
        self.cursor.execute("INSERT INTO Books (title, author) VALUES (?, ?)", (title, author))
        self.conn.commit()
        print(f"✔️ Added '{title}' by {author} to the library!")


    def search_books(self, keyword):
        """Searches books by title or author using a keyword match."""
        
        self.cursor.execute("SELECT book_id, title, author, is_available FROM Books WHERE title LIKE ? OR author LIKE ?", 
                            (f'%{keyword}%', f'%{keyword}%'))
        books = self.cursor.fetchall()
        print(f"\n--- Search Results for '{keyword}' ---")
        if not books:
            print("No matching books found.")
        for b in books:
            status = "Available" if b[3] == 1 else "Issued"
            print(f"ID: {b[0]} | Title: {b[1]} | Author: {b[2]} | Status: {status}")
        print("--------------------------------------")

  
    def issue_book(self, book_id, student_id):
        """Issues a book and marks it unavailable[cite: 100]."""
        self.cursor.execute("SELECT is_available FROM Books WHERE book_id = ?", (book_id,))
        result = self.cursor.fetchone()
        if not result or result[0] == 0:
            print("❌ Error: Book is either invalid or already issued!")
            return
            
        self.cursor.execute("UPDATE Books SET is_available = 0 WHERE book_id = ?", (book_id,))
        today = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cursor.execute("INSERT INTO Issue_Records (book_id, student_id, issue_date) VALUES (?, ?, ?)", 
                            (book_id, student_id, today))
        self.conn.commit()
        print(f"✔️ Book ID {book_id} issued to Student ID {student_id}.")

    
    def return_book(self, book_id):
        """Returns a book and updates its status to available[cite: 101]."""
        self.cursor.execute("UPDATE Books SET is_available = 1 WHERE book_id = ?", (book_id,))
        today = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cursor.execute("UPDATE Issue_Records SET return_date = ? WHERE book_id = ? AND return_date IS NULL", 
                            (today, book_id))
        self.conn.commit()
        print(f"✔️ Book ID {book_id} is back in store inventory.")

   
    def view_available_books(self):
        """Displays all available books in the store[cite: 102]."""
        self.cursor.execute("SELECT book_id, title, author FROM Books WHERE is_available = 1")
        books = self.cursor.fetchall()
        print("\n--- Available Books in Store ---")
        if not books: print("No books available right now.")
        for b in books:
            print(f"ID: {b[0]} | Title: {b[1]} | Author: {b[2]}")
        print("---------------------------------")

    def view_issued_books(self):
        """Displays all currently borrowed books and who has them."""
  
        self.cursor.execute('''
            SELECT Books.book_id, Books.title, Students.name, Issue_Records.issue_date 
            FROM Issue_Records
            JOIN Books ON Issue_Records.book_id = Books.book_id
            JOIN Students ON Issue_Records.student_id = Students.student_id
            WHERE Issue_Records.return_date IS NULL
        ''')
        issued = self.cursor.fetchall()
        print("\n--- Currently Issued Books ---")
        if not issued: print("No books are currently issued.")
        for i in issued:
            print(f"Book ID: {i[0]} | Title: '{i[1]}' | Borrowed By: {i[2]} | On: {i[3]}")
        print("-------------------------------")

    def add_student(self, name, email):
        try:
            self.cursor.execute("INSERT INTO Students (name, email) VALUES (?, ?)", (name, email))
            self.conn.commit()
            print(f"✔️ Registered student '{name}' successfully!")
        except sqlite3.IntegrityError:
            print("❌ Error: A student with this email already exists.")

    def close(self):
        self.conn.close()


if __name__ == "__main__":
    db = LibraryDatabase()
    
    while True:
        print("\n=== Library System Menu ===")
        print("1. Track Available Books")
        print("2. Track Issued Books")
        print("3. Search Books")
        print("4. Issue a Book")
        print("5. Return a Book")
        print("6. Add a New Book")
        print("7. Register a Student")
        print("8. Exit")
        
        choice = input("Choose (1-8): ").strip()
        
        if choice == '1':
            db.view_available_books()
        elif choice == '2':
            db.view_issued_books()
        elif choice == '3':
            kw = input("Enter book title or author keyword to search: ")
            db.search_books(kw)
        elif choice == '4':
            bid = int(input("Enter Book ID to issue: "))
            sid = int(input("Enter Student ID: "))
            db.issue_book(bid, sid)
        elif choice == '5':
            bid = int(input("Enter Book ID to return: "))
            db.return_book(bid)
        elif choice == '6':
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            db.add_book(title, author)
        elif choice == '7':
            name = input("Enter Student Name: ")
            email = input("Enter Student Email: ")
            db.add_student(name, email)
        elif choice == '8':
            db.close()
            print("Exiting system.")
            break