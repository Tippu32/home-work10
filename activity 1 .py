# Program to count digits in a string

# Take input from user
text = input("Enter a string: ")

# Initialize digit counter
digit_count = 0

# Loop through each character in the string
for char in text:
    if char.isdigit():  # Check if character is a digit
        digit_count += 1

# Display result
print("Number of digits in the string:", digit_count)