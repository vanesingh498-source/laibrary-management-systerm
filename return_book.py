from utils import books,issue_books

def return_book():

    student_name=input("Enter student name: ")

    if student_name in issue_books:
        book_name = input("📗 Ente return book name: ").upper()
        total_days=int(input("Enter total days after issue: "))
        record=issue_books[student_name]

        if record["book_name"]==book_name:
            allowed_day=15 
            late_days=total_days-allowed_day
            fine=0

            if late_days>0:
                if late_days<=7:
                    fine=late_days*10
                elif late_days<=14:
                    fine=(7*10)+(late_days-7)*20
                else:
                    fine=(7*10)+(7*20)+(late_days-14)*60
            books[book_name]["available"]+=1        

            del issue_books[student_name]
            print("Book returned succesfully✅")
            print("Fine=",fine)
        else:
            print("This student did not issue this book")   
    else:

        print("student record not found")
