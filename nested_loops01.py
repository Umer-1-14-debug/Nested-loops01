number=int(input("Enter a number"))
for x in range(0, 7):
    for y in range(0, x+1):
        print(number, end=" ")
        number=number+1
    print()