# Input from user
num = int(input("Enter a number: "))

# Initialize digit counter
count = 0

if num == 0:
    count = 1
else:
    # Loop to count digits
    while num != 0:
        num = num // 10
        count += 1

# Output the result
print("Total digits:", count)
