# EXERCISE ONE - YOUR NAME, YOUR CIPHER

# Ask user to enter full name
# Full name: "Chisom Okereke"
full_name = input("Enter your full name: ")
# Take only the first name
first_name = full_name.split()[0]
# Get the number of letters in the first which will be used to shift the letters. 
shift = len(first_name)
# Create empty strings to store results
encrypted_name = ""
decrypted_name = ""
# ---TO  ENCRYPT -----
# Go through each letter in the first name
for char in first_name:

    # If the letter is uppercase (A-Z)
    if "A" <= char <= "Z":

        # Convert letter to number, shift it, then convert back to letter
        shifted_ascii = ((ord(char) - 65 + shift) % 26) + 65
        encrypted_name += chr(shifted_ascii)

    # If the letter is lowercase (a-z)
    elif "a" <= char <= "z":

        # Do the same shifting for lowercase letters
        shifted_ascii = ((ord(char) - 97 + shift) % 26) + 97
        encrypted_name += chr(shifted_ascii)

    # If it's not a letter (like space or symbol), leave it as it is
    else:
        encrypted_name += char

# Show encrypted result
print("Encrypted:", encrypted_name)

# -----DECRYPTION -------

# Go through each letter in the encrypted name
for char in encrypted_name:

    # If uppercase letter
    if "A" <= char <= "Z":

        # Shift backwards to get original letter
        shifted_ascii = ((ord(char) - 65 - shift) % 26) + 65
        decrypted_name += chr(shifted_ascii)

    # If lowercase letter
    elif "a" <= char <= "z":

        # Shift backwards for lowercase letters
        shifted_ascii = ((ord(char) - 97 - shift) % 26) + 97
        decrypted_name += chr(shifted_ascii)

# Show decrypted result
print("Decrypted:", decrypted_name)