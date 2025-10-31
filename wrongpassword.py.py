import random

def generate_wrong_password(correct_password):
    """
    Generates a password that is guaranteed to be different from the correct one.
    """
    characters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*'

    if not correct_password:
        return "NotTheCorrectPassword123"

    last_char = correct_password[-1]

    # Find a character that is NOT the last character
    new_char = last_char
    while new_char == last_char:
        new_char = random.choice(characters)
    
    # Return the password with the last character swapped
    wrong_password = correct_password[:-1] + new_char
    
    return wrong_password

# --- Example Usage ---
correct_pass = "SecureP@ss123"
incorrect_pass = generate_wrong_password(correct_pass)

print(f"Correct Password: {correct_pass}")
print(f"Wrong Password Generated: {incorrect_pass}")