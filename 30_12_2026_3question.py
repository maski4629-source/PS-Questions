# Given an array of integers, count the number of occurrences of the maximum number



text = "programkjghmjhsgfming"
ch = "m"
for i in range (len(text)):
    if text[i] == ch:
        print("First occurrence:",i)
        break
for j in range (len(text)-1,-1,-1):
    if text[j] == ch:
        print("Last occurrence:",j)
        break