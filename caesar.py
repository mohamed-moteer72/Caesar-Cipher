# Store all English alphabet letters in lowercase
letters = 'abcdefghijklmnopqrstuvwxyz'


# Define a function to encrypt the original message using Caesar Cipher
def Encrypt(plaintext, key):

    # Create an empty string to store the encrypted message
    ciphertext = ""

    # Loop through every character in the original message
    for Letter in plaintext:

        # Check if the character is an English alphabet letter
        if Letter.isalpha() and Letter.lower() in letters:

            # Find the position of the current letter in the alphabet
            index = letters.find(Letter.lower())

            # Add the encryption key and use modulo to stay within 0-25
            newindex = (index + key) % 26

            # Get the new encrypted letter from the alphabet
            newLetter = letters[newindex]

            # Check if the original letter was uppercase
            if Letter.isupper():

                # Convert the encrypted letter to uppercase
                newLetter = newLetter.upper()

            # Add the encrypted letter to the ciphertext
            ciphertext += newLetter

        # If the character is not an English letter, keep it unchanged
        else:
            ciphertext += Letter

    # Return the complete encrypted message
    return ciphertext


# Define a function to decrypt the encrypted message using Caesar Cipher
def Decrypt(ciphertext, key):

    # Create an empty string to store the decrypted message
    plaintext = ""

    # Loop through every character in the encrypted message
    for Letter in ciphertext:

        # Check if the character is an English alphabet letter
        if Letter.isalpha() and Letter.lower() in letters:

            # Find the position of the current letter in the alphabet
            index = letters.find(Letter.lower())

            # Subtract the key and use modulo to handle negative indexes
            newindex = (index - key) % 26

            # Get the original letter from the alphabet
            newLetter = letters[newindex]

            # Check if the encrypted letter was uppercase
            if Letter.isupper():

                # Convert the decrypted letter to uppercase
                newLetter = newLetter.upper()

            # Add the decrypted letter to the plaintext
            plaintext += newLetter

        # If the character is not an English letter, keep it unchanged
        else:
            plaintext += Letter

    # Return the complete decrypted message
    return plaintext


# Display the program title
print("=== Caesar Cipher Program ===")


# Start a loop to validate the user's operation choice
while True:

    # Ask the user to choose encryption or decryption
    user_input = input("Do You Want To Encrypt Or Decrypt? (e/d): ").lower()

    # Check if the user entered a valid choice
    if user_input == 'e' or user_input == 'd':

        # Exit the loop when the input is valid
        break

    # Display an error message if the input is invalid
    print("Error: Please Enter e Or d!")


# Check if the user selected encryption mode
if user_input == 'e':

    # Display encryption mode selection
    print("Encryption Mode Selected")

# Otherwise, the user selected decryption mode
else:

    # Display decryption mode selection
    print("Decryption Mode Selected")


# Start a loop to validate the message
while True:

    # Ask the user to enter the message
    message = input("Enter Your Message: ")

    # Check if the message is not empty or only whitespace
    if message.strip():

        # Exit the loop when the message is valid
        break

    # Display an error message if the message is empty
    print("Error: Message Cannot Be Empty!")


# Start a loop to validate the encryption/decryption key
while True:

    # Use try to handle invalid integer input
    try:

        # Ask the user to enter the key and convert it to an integer
        key = int(input("Enter The Key (1-25): "))

        # Check if the key is within the allowed range
        if 1 <= key <= 25:

            # Exit the loop when the key is valid
            break

        # Display an error message if the key is outside the range
        print("Error: Key Must Be Between 1 And 25!")

    # Handle ValueError if the user enters letters or invalid input
    except ValueError:

        # Display an error message explaining the required input
        print("Error: Key Must Be An Integer!")


# Check if the user selected encryption mode
if user_input == 'e':

    # Call the Encrypt function and store the returned result
    result = Encrypt(message, key)

    # Display the encrypted message
    print(f"Encrypted Message: {result}")

# Otherwise, execute the decryption operation
else:

    # Call the Decrypt function and store the returned result
    result = Decrypt(message, key)

    # Display the decrypted message
    print(f"Decrypted Message: {result}")