# Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element 




target = 15
list = [5,10,15,20,25,30,35]
low = 0
high = len(list)-1
while low <= high:
    mid = (low+high)//2
    if list[mid] == target:
        print(mid)
        break
    elif list[mid] < target:
        high = mid-1
    elif list[mid] > target:
        low = mid+1
    if low > high:
        print("-1")
