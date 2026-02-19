u=[]
d=[]
def freq_el(l):
    ck=[]
    for i in range(len(l)):
        el=l[i]
        if el in ck:
            continue
        c=
        for j in range(len(l)):
            if l[j] == el:
                c+=1
        if c>1:
            d.append(el)
        else:
            u.append(el)
        ck.append(el)

freq_el([1,1,2,3,3,4,5,5,6])
print("Unique Elements: ", u)
print("Duplicate Elements: ", d)