from utils import books
def add():
    book_name=input("📘 Enter the book name to add: ").upper()
    book_author=input("Enter author name: ").upper()
    quantity=int(input("Enter quantity: "))

    if book_name in books:
        books[book_name]["quantity"]+=quantity
        books[book_name]["available"]+=quantity
        print("✅Book quantity updated successfully")

    else:    
        books[book_name]={
             "author":book_author,
             "quantity":quantity,
             "available":quantity
    }
    print(f" New Book added successfully ✅: {book_name}")