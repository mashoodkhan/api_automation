li = [1,2,3,4,5,6,7,8,9,10]

find_ele = 5
found=False

for i in range(len(li)):
    if li[i] == find_ele:
        print(f"Element found at index {i}")
        found = True
        break
    else:
        found = False

if found == False:
    print(f"{find_ele} Element not found in the list ")
