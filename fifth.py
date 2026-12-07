
mylist = []

while True:

    print("1.add")
    print("2.remove")
    print("3.show")
    print("4.sort")
    print("5.exit")

    choice = int(input("which? "))

    if choice == 1:
        name = input("enter name: ")
        year = int(input("enter year: "))
        point = int(input("enter point: "))

        mylist.append((name, year, point))

    elif choice == 2:
        lr = input("enter name for delete: ")

        for i in mylist:
            if i[0] == lr:
                mylist.remove(i)
                print("deleted successfully")
                break
        else:
            print("name not found")

    elif choice == 3:
        print(mylist)

    elif choice == 4:
        mylist.sort()
        print("sorted successfully")

    elif choice == 5:
        print("Goodbye!")
        break

    else:
        print("invalid choice")
