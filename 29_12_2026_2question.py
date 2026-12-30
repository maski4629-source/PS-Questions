# Binary search: print the number of comparisons in descending order 




arr = [50,40,30,20,10]
key = int(input(""))

low = 0
high = len(arr)-1
count = 0

while low <= high:
    mid = (low + high)//2
    count = count + 1
    if arr[mid] == key:
        break
    elif arr[mid] < key:
        high = mid - 1
    else:
        low = mid + 1

print(count)
