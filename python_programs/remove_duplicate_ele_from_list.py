li = [1,2,3,3,4,5,5,6,7,7,8,8,9,9,10,10,10,10,10,7,7]

for i in range(len(li)):
    for j in range(i+1,len(li)):
        if li[i] == li[j]:
            li[j] = None

new_list = []

for i in li:
    if i is not None:
        new_list.append(i)

print(new_list)

#----------
list2 = [1,2,3,4,5,5,5,5,6]
lis=set(list2)
print(lis)