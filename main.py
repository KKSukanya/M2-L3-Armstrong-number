# 1) Input number
num = int(input("Enter a number: "))

# 2) Initialize sum
total = 0

# 3) Copy num into temp
temp = num

# 4) Process each digit
while temp > 0:
    digit = temp % 10            # a) get last digit
    total += digit ** 3          # b) add cube of digit
    temp = temp // 10            # c) remove last digit

# 5) Compare and print result
if num == total:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")