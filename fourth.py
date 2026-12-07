money=1000000
while(True):

    print("1.see money")
    print("2.whitdraw")
    print("3.add money")
    print("4.exit")

    choice=int(input("enter the number: "))

    if choice==4:
        break

    elif choice==1:
        print(f"your money is {money} ")
    elif choice==3:
        add=int(input("how much add? : "))
        money+=add
        print(money)
    elif choice==2:
        wid=int(input("how much yo want? : "))
        if money>=wid:
            money -=wid
            print(f"you got {wid}$ from us and your new balance is {money}")