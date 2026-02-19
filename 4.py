def print_freq_greater_than_k(my_list, k):
    checked = []   
    
    for i in range(len(my_list)):
        element = my_list[i]
        if element in checked:
            continue  
        
        freq = 0
        for j in range(len(my_list)):
            if my_list[j] == element:
                freq += 1
        if freq >= k:
            print(f"{element} occurs {freq} times")
        
        checked.append(element)

print_freq_greater_than_k([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], 2)