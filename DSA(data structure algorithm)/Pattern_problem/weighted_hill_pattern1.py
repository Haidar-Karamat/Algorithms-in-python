def hill_pattern(a, b, c):
    """a = number of rows
       b = starting value
       c = invcreament value
    """
    num = b
    for i in range(1, a+1):

        for j in range(i):
            print(num, end=" ")
            num += c
        print()


hill_pattern(a=10, b=1, c=3 )


