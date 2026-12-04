from utils import books
def show():
    if len(books)==0:   
        print("Book not Available in library")
    else:
        print("Available books in libtary")
        for name ,details in books.items():
            print("Book name = ",name,",Author Name = ",details["author"],",Book Quantity = ", details["quantity"],",Available Book = ",details["available"])
            