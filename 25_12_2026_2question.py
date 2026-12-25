# Given an array of years, print all the years that are leap years.
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).

years = [1900, 2000, 2004,2020, 2023, 2024,2100]
for year in years:
    if year%4==0 and year%100!=0 or year%400==0:
        print(year)