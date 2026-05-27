num = int(input("Enter a number: "))
temp = num
total = 0

while temp > 0:
    digit = temp % 10

    # Find factorial
    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    total = total + fact
    temp = temp // 10

# Check Strong Number
if total == num:
    print("Strong Number")
else:
    print("Not a Strong Number")