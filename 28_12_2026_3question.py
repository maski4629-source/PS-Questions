# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR

# Explanation
# Sample Input
# The first line indicates the number of lines of the input
# The next time indicates the items and space with price
# M is Mug, J is Jeans, T is for T shirt, P is for Pen
# Sample Output
# 3 Mugs is 1500
# 1 Jeans is 3000
# 2 Tshirt is 3000





n = int(input())
total =0
for i in range(n):
    s = input().split()
    item = s[0]
    qty = int(s[1])
    if item == "M":
        total = total + 500 * qty
    elif item == "J":
        total = total + 3000 * qty
    elif item == "T":
        total = total + 1500 * qty
    elif item == "P":
        total = total + 10 * qty

print(total)
