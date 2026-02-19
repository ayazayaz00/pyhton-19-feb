def rotate_left(lst):
    first = lst[0]
    for i in range(len(lst)-1):
        lst[i] = lst[i+1]
    lst[-1] = first
    return lst

def rotate_right(lst):
    last = lst[-1]
    for i in range(len(lst)-1, 0, -1):
        lst[i] = lst[i-1]
    lst[0] = last
    return lst

my_list = [1, 2, 3, 4, 5]

print("Original:", my_list)

print("Left Rotate:", rotate_left(my_list))  
print("Right Rotate:", rotate_right(my_list))