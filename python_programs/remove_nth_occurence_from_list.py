#Remove nth Occurance from a list

li = ["Geeks","for","Geeks"]
nth_occurence = 2
word = "Geeks"
count = 0

for i in range(len(li)):
    if li[i] == word:
        count +=1
        if count == nth_occurence:
            del li[i]

print(li)