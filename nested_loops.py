
start=int(input("Enter the starting number."))
last=int(input("Enter th last number"))
for x in range(start, last+1):
    if x>1:
     for y in range(2, x):
        if x%y==0:
            break
        else:
            print(x)
            
     