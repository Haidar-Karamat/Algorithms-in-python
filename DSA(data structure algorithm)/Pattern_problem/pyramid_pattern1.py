

r = int(input('Enter the numbers of rows:-'))
for i in range(0, r):#For rows
    for j in range(0, r-i-1):#For space
        print(end=" ")
    for j in range(0, i+1):#For print *
        print("*", end=" ")
    print()


