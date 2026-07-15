def hill_pattern(a, b, c):#a->starting_term, b->term_difference, c->range of row
    weight = 0
    for i in range(1, c+1):
        for j in range(i):
            print(a, end=" ")
            weight += a
            a += b
        print()
    return weight


print(hill_pattern(3, 2, 5))
