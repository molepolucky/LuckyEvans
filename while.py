
# while.py

# Initialize variables
total = 0
count = 0

# Start while loop
while True:
    number = int(input("Enter a number (-1 to stop): "))

    # Exit condition
    if number == -1:
        break

    # Skip invalid input (0 is not valid)
    if number == 0:
        print("0 is not a valid input, please try again.")
        continue

    # Add valid number to total and increment count
    total += number
    count += 1

# Calculate the average of the valid numbers entered 
if count > 0:
    average = total / count
    print(f"\nAverage of valid numbers entered: {average:.2f}")
else:
    print("\nNo valid numbers were entered.")
