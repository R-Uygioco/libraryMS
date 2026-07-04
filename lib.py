inventory = []

def add_books():
    book_title = input("Input Title: ")
    book_genre = input("Input genre: ")
    book_author = input("Input Author: ")
    book_volume = input("Input Volume (N/A if unavailable): ")
    book = {
        "title": book_title,
        "genre": book_genre,
        "author": book_author,
        "volume": book_volume
    }
    inventory.append(book)

def browse_books():
    print ("Available books:")
    for i in inventory:
        print(f"Book: {i['title']} \nGenre: {i['genre']} \nAuthor: {i['author']} \nVolume: {i['volume']}")

def remove_books():
    book_to_remove = input("Type a book to remove: ")
    for j in inventory:
        if j['title'] == book_to_remove:
            inventory.remove(j)
            print(f"'{book_to_remove}' has been removed")
            break


def main():
    while True:
        print("Library System")
        print("Good day! Please Input your intentions: \n1. Add Book\n2. Browse for Books\n3. Remove Books\n4. Exit")
        choice = input("")
        if choice == "1":
            add_books()
        elif choice == "2":
            browse_books()
        elif choice == "3": 
            remove_books()
        elif choice == "4":
            break

if __name__ == "__main__":
    main()