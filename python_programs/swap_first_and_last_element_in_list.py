li = [1,2,3,4,5,6]

length = len(li)

temp=li[0] # temp = 1
li[0] = li[length-1] #li[0] = 6
li[length-1] = temp #li[6] = 1

print(f"List swapped {li}")




