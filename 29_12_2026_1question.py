array = [4,1,4,8,2,4,10,1]
a = 3
b = 7
sum = 0
for i in range(len(array)):
    if array[i] > a and array[i] < b :
        sum += array[i]
print(sum)