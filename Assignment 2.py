#Exercise 8 — The Vowel DNA Test
#Topics: Strings · Sets · Loops

#Combine your full name + your mother's full name + the street you grew up on into one string. Find: total characters (no spaces), unique letters as a set, vowel percentage, the most repeated letter, and whether the string contains all 5 vowels.


# Store the full name and address in a variable
full_name = "Okereke Chisom Confidence Okereke Chinyere Amaka, Presbytarian Road Afaraukwu, Umuahia"

# Remove all spaces from the string
full_name = full_name.replace(" ", "")

# Count and display the total number of characters
print("Total characters:", len(full_name))

# Create a set of unique letters
unique_letters = set(full_name)
print("Unique letters:", unique_letters)

# Define the vowels
vowels = "aeiou"

# Initialize vowel counter
vowel_count = 0

# Count the number of vowels in the string
for letter in full_name:
    if letter in vowels:
        vowel_count += 1

# Calculate the percentage of vowels
vowel_percentage = (vowel_count / len(full_name)) * 100
print("Vowel percentage:", vowel_percentage)

# Find the most repeated letter
most_repeated = ""
highest_count = 0

for letter in unique_letters:
    count = full_name.count(letter)
    if count > highest_count:
        highest_count = count
        most_repeated = letter

# Display the most repeated letter and its frequency
print("Most repeated letter:", most_repeated)
print("Number of times:", highest_count)

# Check if all five vowels are present
all_vowels = True

for vowel in vowels:
    if vowel not in full_name:
        all_vowels = False

# Display the result
print("Contains all 5 vowels:", all_vowels)