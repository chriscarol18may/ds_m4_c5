# Capture the inputs to match the requested format
num1 = int(input("Enter Largest number : "))
num2 = int(input("Enter Smallest number : "))

# Find the greater of the two numbers to establish our starting point
greater = max(num1, num2)

while True:
    # Check if 'greater' is perfectly divisible by both input numbers
    if (greater % num1 == 0) and (greater % num2 == 0):
        lcm = greater
        break # We found the LCM, exit the loop
    
    # If not, increment by 1 and check again
    greater += 1

print(f"LCM is : {lcm}")