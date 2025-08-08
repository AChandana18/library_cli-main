from database import get_db


db = get_db()
book = db["books"]


def add_book():
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    genre = input("Enter book genre: ")
    year = input("Enter publication year: ")
    available = input("Is the book available? (yes/no): ").lower() == 'yes'
    result=book.insert_one({
        "title": title, 
        "author": author,
        "genre": genre,
        "year": year,
        "available": available
    })

    print(f"\n✅ Book added with ID: {result.inserted_id}\n")
    print(book.find_one({"_id": result.inserted_id}))


def update_book():
    title = input("Enter the title of the book to update: ")
    book_to_update = book.find_one({"title": title})

    if book_to_update:
        print(f"\n📚 Found Book: {book_to_update}\n")

        new_author = input("Enter new author (leave blank to keep current): ")
        new_genre = input("Enter new genre (leave blank to keep current): ")
        new_year = input("Enter new publication year (leave blank to keep current): ")
        new_available = input("Is the book available? (yes/no, leave blank to keep current): ").lower()

        update_fields = {}

        if new_author:
            update_fields["author"] = new_author
        if new_genre:
            update_fields["genre"] = new_genre
        if new_year:
            update_fields["year"] = new_year
        if new_available in ["yes", "no"]:
            update_fields["available"] = new_available == "yes"

        if update_fields:
            result = book.update_one({"title": title}, {"$set": update_fields})
            if result.modified_count > 0:
                print("\n✅ Book updated successfully.\n")
            else:
                print("\n⚠ Book found but no fields were changed.\n")
        else:
            print("\n⚠ No update data provided.\n")
    else:
        print("\n❌ Book not found.\n")


def view_books():
    books = list(book.find())
    if books:
        print("\n📚 All Books in Library:\n")
        for b in books:
            print(f"📖 Title: {b['title']}, Author: {b['author']}, Genre: {b['genre']}, Year: {b['year']}, Available: {b['available']}")
    else:
        print("\n⚠ No books found in the library.\n")


def search_book():
    title = input("Enter the title of the book to search: ")
    found = book.find_one({"title": title})
    if found:
        print(f"\n✅ Found Book:\n{found}\n")
    else:
        print("\n❌ Book not found.\n")


def delete_book():
    title = input("Enter the title of the book to delete: ")
    result = book.delete_one({"title": title})
    if result.deleted_count > 0:
        print("\n🗑 Book deleted successfully.\n")
    else:
        print("\n❌ Book not found or could not be deleted.\n")


        
def summary_report():
    total = book.count_documents({})
    available = book.count_documents({"available": True})
    unavailable = book.count_documents({"available": False})

    print("\n📊 Library Summary Report:\n")
    print(f"📚 Total Books: {total}")
    print(f"✅ Available: {available}")
    print(f"❌ Unavailable: {unavailable}")