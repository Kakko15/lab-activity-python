# Laboratory Activity 2: String Manipulation Challenges
# Set A: The Data Formatter

# -----------------------------------------------------------------------------
# 3. Validation & Search: is_valid_password (Function defined first)
# -----------------------------------------------------------------------------
def is_valid_password(password):
    """
    Checks if a password is at least 8 characters long and contains a digit.
    
    Args:
        password (str): The password string to validate.
        
    Returns:
        bool: True if the password is valid, False otherwise.
    """
    has_digit = False
    # Check for length first for efficiency
    if len(password) < 8:
        return False
        
    # Check for at least one digit
    for char in password:
        if char.isdigit():
            has_digit = True
            break # Exit loop once a digit is found
            
    return has_digit

# -----------------------------------------------------------------------------
# 4. Complex Manipulation: reverse_words (Function defined first)
# -----------------------------------------------------------------------------
def reverse_words(sentence):
    """
    Reverses the order of words in a given sentence.
    
    Args:
        sentence (str): The input sentence.
        
    Returns:
        str: The sentence with the words in reverse order.
    """
    # 1. Split the sentence into a list of words
    words = sentence.split()
    
    # 2. Reverse the list
    reversed_word_list = words[::-1] # Or use words.reverse()
    
    # 3. Join the list back into a string with spaces
    return " ".join(reversed_word_list)

# -----------------------------------------------------------------------------
# --- Main script execution and demonstration ---
# -----------------------------------------------------------------------------
if __name__ == "__main__":

    # -------------------------------------------------------------------------
    # 1. Slicing & Methods
    # -------------------------------------------------------------------------
    print("--- Task 1: Slicing & Methods ---")
    # Ask for user input and remove any leading/trailing whitespace
    full_name = input("Please enter your full name (first and last): ").strip()
    
    # Split the name into parts (e.g., "John Doe" -> ["John", "Doe"])
    name_parts = full_name.split()
    
    # Extract, capitalize, and assign the names
    first_name = name_parts[0].capitalize()
    last_name = name_parts[1].capitalize()
    
    print(f"First Name: {first_name}")
    print(f"Last Name: {last_name}")
    print("-" * 20)
    
    # -------------------------------------------------------------------------
    # 2. Formatting
    # -------------------------------------------------------------------------
    print("\n--- Task 2: Formatting ---")
    timestamp = "20241006" # Using a fixed date as requested
    
    # Create the filename using an f-string and converting names to lowercase
    file_name = f"{first_name.lower()}_{last_name.lower()}_report_{timestamp}.txt"
    
    print(f"Generated filename: {file_name}")
    print("-" * 20)

    # -------------------------------------------------------------------------
    # 3. Validation & Search (Demonstration)
    # -------------------------------------------------------------------------
    print("\n--- Task 3: Validation & Search ---")
    # Test cases for the password validator
    pw1 = "password123"
    pw2 = "short"
    pw3 = "justletters"
    pw4 = "1234567"
    
    print(f"'{pw1}' is valid: {is_valid_password(pw1)}")
    print(f"'{pw2}' is valid: {is_valid_password(pw2)}")
    print(f"'{pw3}' is valid: {is_valid_password(pw3)}")
    print(f"'{pw4}' is valid: {is_valid_password(pw4)}")
    print("-" * 20)

    # -------------------------------------------------------------------------
    # 4. Complex Manipulation (Demonstration)
    # -------------------------------------------------------------------------
    print("\n--- Task 4: Complex Manipulation ---")
    original_sentence = "Python is fun"
    reversed_sentence = reverse_words(original_sentence)
    
    print(f"Original: '{original_sentence}'")
    print(f"Reversed: '{reversed_sentence}'")
    print("-" * 20)