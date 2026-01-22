from database import connect

def add_book(title, author):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO books (title, author, status, issued_to) VALUES (?, ?, ?, ?)",
        (title, author, 'Available', '')
    )
    conn.commit()
    conn.close()
    print("✅ Book Added Successfully")

def view_books():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()
    conn.close()

    print("\n📚 Library Books")
    print("ID | Title | Author | Status | Issued To")
    print("-"*50)
    for r in rows:
        print(r)

def issue_book(book_id, user):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT status FROM books WHERE id=?", (book_id,))
    result = cur.fetchone()

    if result and result[0] == 'Available':
        cur.execute(
            "UPDATE books SET status=?, issued_to=? WHERE id=?",
            ('Issued', user, book_id)
        )
        print("📕 Book Issued Successfully")
    else:
        print("❌ Book Not Available")

    conn.commit()
    conn.close()

def return_book(book_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "UPDATE books SET status=?, issued_to=? WHERE id=?",
        ('Available', '', book_id)
    )

    conn.commit()
    conn.close()
    print("📗 Book Returned Successfully")
