MAX_BOOKS = 100

# Parallel arrays for persistent library records (pre-populated with 3 sample books)
book_ids = ["B001", "B002", "B003"] + [""] * (MAX_BOOKS - 3)
book_titles = ["Noli Me Tangere", "Introduction to Python", "General Chemistry"] + [""] * (MAX_BOOKS - 3)
book_authors = ["Jose Rizal", "Guido van Rossum", "Raymond Chang"] + [""] * (MAX_BOOKS - 3)
book_categories = ["Literature", "Computer Science", "Science"] + [""] * (MAX_BOOKS - 3)
is_available = [True, False, True] + [False] * (MAX_BOOKS - 3)
borrower_names = ["", "Juan Dela Cruz", ""] + [""] * (MAX_BOOKS - 3)
borrow_dates = ["", "2026-12-01", ""] + [""] * (MAX_BOOKS - 3)
due_dates = ["", "2026-12-08", ""] + [""] * (MAX_BOOKS - 3)
borrow_statuses = ["Available", "Borrowed", "Available"] + [""] * (MAX_BOOKS - 3)
borrow_counts = [4, 7, 2] + [0] * (MAX_BOOKS - 3)

book_count = 3


def find_book_index(target_id):
    for idx in range(book_count):
        if book_ids[idx] == target_id:
            return idx
    return -1


def book_management_menu():
    global book_count
    sub_choice = 0

    while sub_choice != 5:
        print("\n--- BOOK MANAGEMENT ---")
        print("1. Add New Book")
        print("2. Edit Existing Book")
        print("3. Delete Book")
        print("4. View All Books")
        print("5. Return to Librarian Dashboard")
        try:
            sub_choice = int(input("Enter choice (1-5): ").strip())
        except ValueError:
            sub_choice = -1

        if sub_choice == 1:
            if book_count < MAX_BOOKS:
                new_id = input("Enter Book ID (e.g., B004): ").strip()
                if find_book_index(new_id) != -1:
                    print("Error: Book ID already exists!")
                else:
                    book_ids[book_count] = new_id
                    book_titles[book_count] = input("Enter Book Title: ").strip()
                    book_authors[book_count] = input("Enter Author Name: ").strip()
                    book_categories[book_count] = input("Enter Category (e.g., Science, Fiction, History): ").strip()
                    is_available[book_count] = True
                    borrower_names[book_count] = ""
                    borrow_dates[book_count] = ""
                    due_dates[book_count] = ""
                    borrow_statuses[book_count] = "Available"
                    borrow_counts[book_count] = 0
                    book_count += 1
                    print("Book added successfully!")
            else:
                print("Error: Library database is full!")

        elif sub_choice == 2:
            target_id = input("Enter Book ID to edit: ").strip()
            idx = find_book_index(target_id)
            if idx != -1:
                print(f"Current Title: {book_titles[idx]}")
                book_titles[idx] = input("Enter New Title: ").strip()
                print(f"Current Author: {book_authors[idx]}")
                book_authors[idx] = input("Enter New Author: ").strip()
                print(f"Current Category: {book_categories[idx]}")
                book_categories[idx] = input("Enter New Category: ").strip()
                print("Book information updated successfully!")
            else:
                print("Book ID not found.")

        elif sub_choice == 3:
            target_id = input("Enter Book ID to delete: ").strip()
            idx = find_book_index(target_id)
            if idx != -1:
                if is_available[idx]:
                    confirm = input(f"Are you sure you want to delete '{book_titles[idx]}'? (Y/N): ").strip()
                    if confirm in ("Y", "y"):
                        for j in range(idx, book_count - 1):
                            book_ids[j] = book_ids[j + 1]
                            book_titles[j] = book_titles[j + 1]
                            book_authors[j] = book_authors[j + 1]
                            book_categories[j] = book_categories[j + 1]
                            is_available[j] = is_available[j + 1]
                            borrower_names[j] = borrower_names[j + 1]
                            borrow_dates[j] = borrow_dates[j + 1]
                            due_dates[j] = due_dates[j + 1]
                            borrow_statuses[j] = borrow_statuses[j + 1]
                            borrow_counts[j] = borrow_counts[j + 1]
                        book_count -= 1
                        print("Book deleted successfully.")
                    else:
                        print("Deletion cancelled.")
                else:
                    print("Cannot delete a book that is currently borrowed!")
            else:
                print("Book ID not found.")

        elif sub_choice == 4:
            print("\n--- COMPLETE LIBRARY CATALOG ---")
            if book_count == 0:
                print("No books in the catalog.")
            else:
                for i in range(book_count):
                    if is_available[i]:
                        print(f"{book_ids[i]} | {book_titles[i]} | {book_authors[i]} ({book_categories[i]}) - [AVAILABLE]")
                    else:
                        print(
                            f"{book_ids[i]} | {book_titles[i]} | {book_authors[i]} ({book_categories[i]}) "
                            f"- [BORROWED by {borrower_names[i]} | Due: {due_dates[i]}]"
                        )

        elif sub_choice != 5:
            print("Invalid option. Please choose 1-5.")


def borrowing_management():
    print("\n--- BORROWING MANAGEMENT ---")
    target_id = input("Enter Book ID to borrow: ").strip()
    idx = find_book_index(target_id)

    if idx != -1:
        if is_available[idx]:
            print(f"Selected Book: {book_titles[idx]} by {book_authors[idx]}")
            borrower_names[idx] = input("Enter Borrower Name (Student/Teacher): ").strip()
            borrow_dates[idx] = input("Enter Borrowing Date (YYYY-MM-DD): ").strip()
            due_dates[idx] = input("Enter Due Date (YYYY-MM-DD): ").strip()
            is_available[idx] = False
            borrow_statuses[idx] = "Borrowed"
            borrow_counts[idx] += 1
            print("Transaction Recorded! Book marked as Borrowed.")
        else:
            print(f"Unavailable: This book is currently borrowed by {borrower_names[idx]} (Due: {due_dates[idx]}).")
    else:
        print("Book ID not found.")


def book_return_management():
    print("\n--- BOOK RETURN MANAGEMENT ---")
    target_id = input("Enter Book ID to return: ").strip()
    idx = find_book_index(target_id)

    if idx != -1:
        if not is_available[idx]:
            print(f"Book: {book_titles[idx]} | Borrower: {borrower_names[idx]}")
            print(f"Borrowed Date: {borrow_dates[idx]} | Due Date: {due_dates[idx]}")
            return_date = input("Enter Actual Return Date (YYYY-MM-DD): ").strip()

            # YYYY-MM-DD format allows direct string comparison
            if return_date > due_dates[idx]:
                print(f"STATUS: OVERDUE RETURN! (Due: {due_dates[idx]}, Returned: {return_date})")
            else:
                print("STATUS: RETURNED ON TIME!")

            is_available[idx] = True
            borrow_statuses[idx] = "Available"
            borrower_names[idx] = ""
            borrow_dates[idx] = ""
            due_dates[idx] = ""
            print("Book availability updated to Available.")
        else:
            print("This book is already marked as Available in the library.")
    else:
        print("Book ID not found.")


def show_statistics():
    print("\n--- LIBRARY RECORDS & STATISTICS ---")
    available_count = 0
    borrowed_count = 0
    most_borrowed_idx = 0

    for i in range(book_count):
        if is_available[i]:
            available_count += 1
        else:
            borrowed_count += 1

        if borrow_counts[i] > borrow_counts[most_borrowed_idx]:
            most_borrowed_idx = i

    print(f"Total Books in Catalog: {book_count}")
    print(f"Available Books: {available_count}")
    print(f"Currently Borrowed Books: {borrowed_count}")
    if book_count > 0:
        print(f"Most Borrowed Book: {book_titles[most_borrowed_idx]} ({borrow_counts[most_borrowed_idx]} total borrows)")


def librarian_portal():
    menu_choice = 0
    while menu_choice != 5:
        print("\n--------------------------------------------------")
        print("LIBRARIAN DASHBOARD")
        print("1. Book Management (Add / Edit / Delete / View)")
        print("2. Borrowing Management (Borrow a Book)")
        print("3. Book Return Management (Return & Overdue Check)")
        print("4. Library Records and Statistics")
        print("5. Back to Role Selection")
        try:
            menu_choice = int(input("Enter choice (1-5): ").strip())
        except ValueError:
            menu_choice = -1

        if menu_choice == 1:
            book_management_menu()
        elif menu_choice == 2:
            borrowing_management()
        elif menu_choice == 3:
            book_return_management()
        elif menu_choice == 4:
            show_statistics()
        elif menu_choice != 5:
            print("Invalid choice. Please enter 1-5.")


def student_teacher_portal():
    sub_choice = 0
    while sub_choice != 3:
        print("STUDENT / TEACHER BOOK AVAILABILITY PORTAL")
        print("1. Search Book by ID or Title")
        print("2. View All Available Books")
        print("3. Back to Role Selection")
        try:
            sub_choice = int(input("Enter choice (1-3): ").strip())
        except ValueError:
            sub_choice = -1

        if sub_choice == 1:
            query = input("Enter Book ID or Exact Title to check: ").strip()
            match_count = 0
            for i in range(book_count):
                if book_ids[i] == query or book_titles[i] == query:
                    match_count += 1
                    if is_available[i]:
                        print(f"{book_ids[i]} | {book_titles[i]} by {book_authors[i]} -> [AVAILABLE FOR BORROWING]")
                    else:
                        print(f"{book_ids[i]} | {book_titles[i]} by {book_authors[i]} -> [CURRENTLY BORROWED | Due back: {due_dates[i]}]")
            if match_count == 0:
                print("No matching book found in the library catalog.")

        elif sub_choice == 2:
            print("\n--- AVAILABLE BOOKS ---")
            match_count = 0
            for i in range(book_count):
                if is_available[i]:
                    match_count += 1
                    print(f"{book_ids[i]} | {book_titles[i]} by {book_authors[i]} ({book_categories[i]})")
            if match_count == 0:
                print("No books are currently available.")

        elif sub_choice != 3:
            print("Invalid choice. Please enter 1-3.")


def main():
    role_choice = 0
    while role_choice != 3:
        print("LIBRARY BOOK BORROWING MANAGEMENT SYSTEM")
        print("Select User Role:")
        print("1. Librarian (Full Management Access)")
        print("2. Student / Teacher (Check Book Availability)")
        print("3. Exit Application")
        try:
            role_choice = int(input("Enter choice (1-3): ").strip())
        except ValueError:
            role_choice = -1

        if role_choice == 1:
            librarian_portal()
        elif role_choice == 2:
            student_teacher_portal()
        elif role_choice == 3:
            print("Thank you for using the Library Book Borrowing Management System!")
        else:
            print("Invalid selection. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()