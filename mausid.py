x = int(input("Enter the number to multiply: "))
y = int(input("How many times should it multiply? "))
if x > 0 and y > 0:
    result = 1   
    for _ in range(y):
        result *= x        
    print(f"The calculation result is: {result}")
else:
    print("Please enter positive numbers only.")
