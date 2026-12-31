# Find the second maximum in an array of integers assume all elements are unique and no element is repeated again.



arr = [30,50,10,59,100,24]
fir = arr[0]
sec = arr[0]
for i in range(1, len(arr)):
    if arr[i] > fir:
        sec = fir
        fir = arr[i]
    elif arr[i] > sec:
        sec = arr[i]
print(sec)