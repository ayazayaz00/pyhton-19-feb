list1 = []
for i in range(1, 21):
    list1.append(i)

list2 = []
index = 3
while index <= 17:
    list2.append(list1[index])
    index += 2 

print("Original list:", list1)
print("Second list:", list2)