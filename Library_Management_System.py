import csv
import os

print("=============================")
print("******** LIBRARY MANAGEMENT SYSTEM ********")
print("===================================")


def add():
    with open("library.csv", "a", newline="") as f:
        w = csv.writer(f)

        if os.path.getsize("library.csv") == 0:
            w.writerow(["BookID", "BookName", "AuthorName", "Category"])

        while True:
            Bid = input("Enter Book ID: ")
            Bn = input("Enter book name: ")
            AN = input("Enter author name: ")
            C = input("Enter category: ")

            w.writerow([Bid, Bn, AN, C])

            ch_more = input("More records (y/n)? ")
            if ch_more.lower() == "n":
                break


def view():
    try:
        with open("library.csv", "r", newline="") as f:
            rows = list(csv.reader(f))

        if len(rows) <= 1:
            print("No books available.")
            return

        for row in rows:
            print(" | ".join(row))

    except FileNotFoundError:
        print("Library file not found.")


def search():
    book_id = input("Enter the Book ID: ")

    try:
        with open("library.csv", "r", newline="") as f:
            r = csv.reader(f)
            found = False

            for row in r:
                if row[0] == book_id:
                    print("The book has been found.")
                    print("Book ID:", row[0])
                    print("Book Name:", row[1])
                    print("Author Name:", row[2])
                    print("Category:", row[3])
                    found = True
                    break

            if not found:
                print("Book not found. Invalid Book ID.")

    except FileNotFoundError:
        print("Library file not found.")


def issue():
    book_id = input("Enter Book ID of the book to issue: ")
    issue_date = input("Enter issuing date (YYYY-MM-DD): ")
    due_date = input("Enter due date (YYYY-MM-DD): ")

    try:
        with open("library.csv", "r", newline="") as f:
            books = list(csv.reader(f))

        found = None
        for row in books[1:]:
            if row[0] == book_id:
                found = row
                break

        if found is None:
            print("Invalid Book ID.")
            return

        issued = []
        if os.path.exists("issue.csv"):
            with open("issue.csv", "r", newline="") as f:
                issued = list(csv.reader(f))

        if any(row[0] == book_id and row[-1] == "Issued"
               for row in issued[1:]):
            print("This book is already issued.")
            return

        with open("issue.csv", "a", newline="") as f:
            w = csv.writer(f)

            if os.path.getsize("issue.csv") == 0:
                w.writerow([
                    "BookID", "BookName", "AuthorName", "Category",
                    "IssueDate", "DueDate", "Status"
                ])

            w.writerow(found + [issue_date, due_date, "Issued"])

        print("Book issued successfully.")
        print("Issuing date:", issue_date)
        print("Due date:", due_date)

    except FileNotFoundError:
        print("Library file not found.")


def view_issued():
    try:
        with open("issue.csv", "r", newline="") as f:
            rows = list(csv.reader(f))

        if len(rows) <= 1:
            print("No issued books found.")
            return

        for row in rows:
            print(" | ".join(row))

    except FileNotFoundError:
        print("No issued books found.")


def return_book():
    book_id = input("Enter Book ID of the book to return: ")
    return_date = input("Enter date of returning the book: ")

    try:
        with open("issue.csv", "r", newline="") as f:
            rows = list(csv.reader(f))

        found = False

        for index in range(1, len(rows)):
            if rows[index][0] == book_id and rows[index][-1] == "Issued":
                rows[index][-1] = "Returned"
                found = True

                with open("return.csv", "a", newline="") as f:
                    w = csv.writer(f)

                    if os.path.getsize("return.csv") == 0:
                        w.writerow(rows[0] + ["ReturnDate"])

                    w.writerow(rows[index] + [return_date])

                break

        if found:
            with open("issue.csv", "w", newline="") as f:
                w = csv.writer(f)
                w.writerows(rows)

            print("Book returned successfully.")
            print("Return Date:", return_date)
        else:
            print("Book is already returned or Book ID is invalid.")

    except FileNotFoundError:
        print("Issue file not found.")


def view_returned():
    try:
        with open("return.csv", "r", newline="") as f:
            rows = list(csv.reader(f))

        if len(rows) <= 1:
            print("No returned books found.")
            return

        for row in rows:
            print(" | ".join(row))

    except FileNotFoundError:
        print("No returned books found.")


while True:
    print("\n==========")
    print("Main Menu")
    print("==========")
    print("1. Add books")
    print("2. View all books")
    print("3. Search book & details")
    print("4. Issue Books")
    print("5. View Issued books")
    print("6. Return Books")
    print("7. View Returned books")
    print("8. Exit")

    ch = input("Enter your choice: ")

    if ch == "1":
        add()
    elif ch == "2":
        view()
    elif ch == "3":
        search()
    elif ch == "4":
        issue()
    elif ch == "5":
        view_issued()
    elif ch == "6":
        return_book()
    elif ch == "7":
        view_returned()
    elif ch == "8":
        print("Thank you for using Library Management System.")
        break
    else:
        print("Invalid choice. Please try again.")
