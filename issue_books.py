from utils import books, issue_books

def issue():

    student_name=input("Enter student name: ")
    book_name = input("📕 Enter book name for issue: ").upper()
    issue_date=input("Enter issue date(DD/MM/YYYY): ")
    days=int(input("Enter total days for issue: "))
    
    if book_name in books and books[book_name]["available"]>0:
        books[book_name]["available"]-=1
        issue_books[student_name]={
            "book_name":book_name,
            "issue_date":issue_date,
            "days":days
        }
        print("Book assigned successfully✅")
    else:
        print("Book not available")
