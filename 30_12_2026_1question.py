# Given a string, write a program to count and print the total number of vowels (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels.




s = input()
count = 0

for ch in s:
    if ch in "aeiouAEIOU":
        count = count + 1
print(count)
