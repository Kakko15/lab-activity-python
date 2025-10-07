# Laboratory Activity 1: Mastering Functions
# Set A: The Math and Greeting Bot

# -----------------------------------------------------------------------------
# 1. Basic Function: calculate_area
# -----------------------------------------------------------------------------
def calculate_area(length, width):
    """
    Calculates the area of a rectangle.
    
    Args:
        length (float or int): The length of the rectangle.
        width (float or int): The width of the rectangle.
        
    Returns:
        float or int: The calculated area of the rectangle.
    """
    return length * width

# -----------------------------------------------------------------------------
# 2. Default Parameter: greet_user
# -----------------------------------------------------------------------------
def greet_user(name, greeting="Hello"):
    """
    Generates a greeting for a user with a customizable message.
    
    Args:
        name (str): The name of the user to greet.
        greeting (str, optional): The greeting message. Defaults to "Hello".
        
    Returns:
        str: A formatted greeting string.
    """
    return f"{greeting}, {name}!"

# -----------------------------------------------------------------------------
# 3. *args Practice: find_max
# -----------------------------------------------------------------------------
def find_max(*args):
    """
    Finds the maximum number from a variable number of arguments without using
    the built-in max() function for the core logic.
    
    Args:
        *args: A variable number of numeric arguments.
        
    Returns:
        The largest number among the arguments, or None if no arguments are given.
    """
    # Handle the case where no arguments are provided
    if not args:
        return None
        
    # Assume the first number is the largest to start
    max_number = args[0]
    
    # Iterate through the rest of the numbers to find the true maximum
    for number in args[1:]:
        if number > max_number:
            max_number = number
            
    return max_number

# -----------------------------------------------------------------------------
# 4. **kwargs Practice: create_user_profile
# -----------------------------------------------------------------------------
def create_user_profile(first_name, last_name, **kwargs):
    """
    Creates a user profile dictionary from required and optional information.
    
    Args:
        first_name (str): The user's first name.
        last_name (str): The user's last name.
        **kwargs: Arbitrary keyword arguments for additional profile details.
        
    Returns:
        dict: A dictionary containing all user information.
    """
    profile = {
        'first_name': first_name,
        'last_name': last_name
    }
    # Add all the optional keyword arguments to the profile
    profile.update(kwargs)
    return profile

# -----------------------------------------------------------------------------
# --- Demonstration of Functions ---
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    
    print("--- Task 1: calculate_area ---")
    area = calculate_area(10, 5)
    print(f"The area of a 10x5 rectangle is: {area}")
    print("-" * 20)

    print("\n--- Task 2: greet_user ---")
    # Using the default greeting
    default_greeting = greet_user("Alice")
    print(f"Default greeting: {default_greeting}")
    # Using a custom greeting
    custom_greeting = greet_user("Bob", "Good morning")
    print(f"Custom greeting: {custom_greeting}")
    print("-" * 20)

    print("\n--- Task 3: find_max ---")
    largest_num = find_max(1, 10, 2, 99, 45, -5)
    print(f"The largest number in (1, 10, 2, 99, 45, -5) is: {largest_num}")
    # You can check your work with the built-in max()
    # print(f"Check with max(): {max(1, 10, 2, 99, 45, -5)}")
    print("-" * 20)
    
    print("\n--- Task 4: create_user_profile ---")
    # This is the exact example from the problem description
    user_profile = create_user_profile("Jane", "Doe", age=28, city="Paris", role="Engineer")
    print("User profile created:")
    print(user_profile)
    print("-" * 20)