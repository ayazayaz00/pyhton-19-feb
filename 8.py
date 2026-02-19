def shift(l):
    ans = [0] * len(l)   
    idx = 0                
    
    for i in range(len(l)):
        if l[i] != 0:       
            ans[idx] = l[i]
            idx += 1        
    
    return ans

my_list = [0, 1, 0, 3, 12, 0, 5]
print("Original List:", my_list)
print("After Shifting Zeroes:", shift(my_list))