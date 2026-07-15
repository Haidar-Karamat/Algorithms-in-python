#---1:-without using any other list or built in function in python
#def remove_duplicacy(arr):
#    size = len(arr)
#    i = 0
#    while i < size:
#        j = i + 1
#        while j < size:
#            if arr[i] == arr[j]:
#                arr.pop(j)
#                size -= 1
#            else:
#                j += 1
#        i += 1
#    return arr
        
#---2:-Using built in function(dict.fromkeys())
def remove_duplicacy(arr):
    arr = list(dict.fromkeys(arr))
    return arr

if __name__ == '__main__':
    arr = [33, 4, 67, 4, 78, 4]
    arr = remove_duplicacy(arr)
    print(arr)


