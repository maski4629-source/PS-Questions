# Given a number, check if it's a prime number or not. 




n = int(input("Enter a number: "))

if n <= 1:
    print("Not a prime number")
else:
    for i in range(2, n+1):
        if n % i == 0:
            print("Not a prime number")
            break
    else:
        print("It's Prime number")
