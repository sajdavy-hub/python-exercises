salary=int(input("how much is your salary : "))

bflag=int(input("do you have baby? yes(1) no(0) : "))

if(salary<=10):
    print("you are moaf")
    salary=salary
    if bflag==1:
        salary-=0.5
elif(salary<=25):
    print("10 percent tax")
    salary=(salary-(salary*(10/100)))
else:
    print("20 percent tax")
    salary=(salary-(salary*(20/100)))

if bflag==1:
    salary+=0.5

print(f"your final salary with tax is {salary}")