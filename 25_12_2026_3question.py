# Given an array of strings, find the string that comes first alphabetically without using any library functions. 



words = ["apple","orange","mango","papayah","one"]
for word in words:
    if word[0] in "aeiouAEIOU":
        print(word)