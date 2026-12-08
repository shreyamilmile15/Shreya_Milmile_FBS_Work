from book import Book
books = {}
while True:
    print("\n1.Add  2.Delete  3.Display  4.Search  5.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        bid = int(input("Book ID: "))
        name = input("Book Name: ")
        price = float(input("Price: "))
        author = input("Author: ")
        books[bid] = Book(bid, name, price, author)
        print("Book Added Successfully")

    elif ch == 2:
        bid = int(input("Enter ID: "))
        books.pop(bid, None)
        
    elif ch == 3:
        for b in books.values():
            print(b.bid, b.name, b.price, b.author)

    elif ch == 4:
        bid = int(input("Enter ID: "))
        if bid in books:
            b = books[bid]
            print(b.bid, b.name, b.price, b.author)
        else:
            print("Book Not Found")

    elif ch == 5:
        break
    else:
        print("Invalid Choice")

