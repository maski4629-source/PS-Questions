# Find GCD between 3 numbers



num = int(input(""))
num_1 = int(input(""))
num_2 = int(input(""))
min = 0
if num < num_1 and num < num_2:
    min = num
elif num > num_1 and num_2 > num_1:
    min = num_1
else:
    min = num_2
    for i in range (min):
        if num%i==0 and num_1%i==0 and num_2%i==0:
            print(i)