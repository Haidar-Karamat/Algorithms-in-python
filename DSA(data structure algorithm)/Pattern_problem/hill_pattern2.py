#add increamnet value as per your need

r = int(input("Enter number of rows:-"))
k = 1
for i in range(1, r+1):
    for j in range(1, k+1):
        print("*", end=" ")
    k += 2   #k variable for increment
    print()