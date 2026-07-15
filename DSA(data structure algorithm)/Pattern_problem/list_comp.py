list_comp = [x for x in range(1, 51) if x%2 == 0]
print(list_comp)

sample_lis = [int(z) for z in range(1, 45) if z%5 == 0]
print(sample_lis)

enter_value = input("Enter int data type=")
try:
    int_value = int(enter_value)
    print(f"your required int type {int_value}")
except ValueError as e:
    print(e)
