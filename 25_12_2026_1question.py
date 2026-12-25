
# Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element.



numbers = [1, 2, 3, 4, 5, 6, 7, 345, 6556] 
search = 7
low = 0
high = len(numbers)-1
count = 0
while low<=high:
    mid = (low+high)//2
    count += 1
    if numbers[mid] == search:
        print(mid)
        break
    elif numbers[mid] > search:  
        high = mid -1
    else:                        
        low = mid +1
else:
    print("-1")

print(count)
