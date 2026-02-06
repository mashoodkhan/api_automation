# Find maximium and minimum elements in an array

arr = [10,322,4,1,44]

max = arr[0]
min = arr[len(arr)-1]

for i in range(1,len(arr)):
    if arr[i] > max:
        max = arr[i]
    elif arr[i] < min:
        min = arr[i]
print(f"Max: {max}, Min: {min}")
