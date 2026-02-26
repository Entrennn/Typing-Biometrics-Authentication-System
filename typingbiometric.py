# Typing Biometric Authentication System
# This program checks user identity based on typing rhythm
# Everyone types differently, so timing between key presses is unique.

import time     # Used to measure typing time between key presses
import json     # Used to store and read user data in a file
import math     # Used for mathematical calculation (distance formula)
import os       # Used to check if the file exists

DATA_FILE = "users_data.json"   # File name where all user data will be saved
THRESHOLD = 0.35                # Lower number = stricter matching (more secure)

# Class to store user details
class UserProfile:
    def __init__(self, username, password, pattern):
        self.username = username      # Save user's name
        self.password = password      # Save user's password
        self.pattern = pattern        # Save user's typing pattern (time gap list)

# Function to calculate average timing pattern
def calculate_mean(samples):
    """Takes many timing samples and finds their average"""
    mean = []   # List to store average values
    for i in range(len(samples[0])):  # Loop through each position in timing
        total = 0                     # Start total at 0
        for s in samples:             # Go through every sample
            total += s[i]             # Add each value to total
        mean.append(total / len(samples))  # Find average for that position
    return mean                       # Return final average pattern

# Function to calculate difference between two typing patterns
def euclidean_distance(p1, p2):
    """Measures how far two typing patterns are apart"""
    total = 0                         # Start total difference at 0
    for i in range(len(p1)):          # Go through each pair of values
        total += (p1[i] - p2[i]) ** 2 # Find square of the difference
    return math.sqrt(total)           # Return square root of total (Euclidean distance)

# Function to capture typing pattern from user
def capture_typing(password):
    """Asks user to type the password and measures time gaps"""
    print("\nType this password exactly as shown:")   # Tell user what to type
    print(password)                                   # Show password on screen
    timings = []                                      # Empty list to store time gaps
    start_time = None                                 # Variable to remember last key time

    for ch in password:                               # Loop through each letter of password
        input(f"Press Enter for '{ch}'")              # Ask user to press Enter for each key
        current = time.time()                         # Record current time when key pressed
        if start_time:                                # If not first key
            timings.append(current - start_time)      # Save time difference from last key
        start_time = current                          # Update start time to current
    return timings                                    # Return all recorded time gaps

# Function to save user data into file
def save_user(user):
    """Saves username, password and typing pattern into JSON file"""
    data = {}                                         # Start with empty dictionary
    if os.path.exists(DATA_FILE):                     # Check if file already exists
        with open(DATA_FILE, "r") as f:               # Open file for reading
            data = json.load(f)                       # Load existing data from file

    data[user.username] = {                           # Create new user record
        "password": user.password,                    # Save password
        "pattern": user.pattern                       # Save typing pattern
    }

    with open(DATA_FILE, "w") as f:                   # Open file to write
        json.dump(data, f, indent=4)                  # Save all user data nicely formatted

# Function to load a user's data
def load_user(username):
    """Find user data from file using username"""
    if not os.path.exists(DATA_FILE):                 # If file does not exist
        return None                                   # Return nothing
    with open(DATA_FILE, "r") as f:                   # Open file for reading
        data = json.load(f)                           # Load data
    return data.get(username, None)                   # Return user info if found

# Register new user
def register():
    print("\n=== Register New User ===")              # Show section title
    username = input("Enter username: ")              # Ask for username
    password = input("Enter password: ")              # Ask for password

    print("\nWe will record your typing pattern 3 times.")  # Explain process
    samples = []                                      # List to store all attempts

    for i in range(3):                                # Repeat 3 times
        print(f"\nAttempt {i + 1}:")                  # Show attempt number
        timings = capture_typing(password)            # Record typing timing
        samples.append(timings)                       # Add it to samples list

    pattern = calculate_mean(samples)                 # Find average pattern

    user = UserProfile(username, password, pattern)   # Create user object
    save_user(user)                                   # Save user to file
    print("\nRegistration complete! You are now enrolled.\n")  # Show success message

# Login existing user
def login():
    print("\n=== Login ===")                          # Show login title
    username = input("Enter username: ")              # Ask for username
    data = load_user(username)                        # Try to load user data

    if not data:                                      # If user not found
        print("User not found.\n")                    # Show message
        return                                        # Stop function

    password = input("Enter password: ")              # Ask for password
    if password != data["password"]:                  # Check password correctness
        print("Incorrect password.\n")                # Wrong password message
        return                                        # Stop function

    print("\nType the password again for biometric check:")  # Ask to retype password
    timings = capture_typing(password)                # Capture typing pattern again
    distance = euclidean_distance(timings, data["pattern"])  # Compare new pattern to saved one

    print(f"\nTyping difference score: {distance:.4f}")      # Show difference score

    if distance < THRESHOLD:                          # If difference is small (similar typing)
        print("✅ Access Granted – your typing matches!\n")   # Access approved
    else:
        print("❌ Access Denied – typing does not match.\n")  # Access denied

# Main menu of the program
def main():
    """This is where the program starts and shows the menu"""
    while True:                                       # Keep showing menu until user exits
        print("==== Typing Biometric Authentication ====")  # Program title
        print("1. Register")                          # Option 1 for registration
        print("2. Login")                             # Option 2 for login
        print("3. Exit")                              # Option 3 to exit
        choice = input("Choose option: ")             # Ask user for choice

        if choice == "1":                             # If user chooses 1
            register()                                # Call register function
        elif choice == "2":                           # If user chooses 2
            login()                                   # Call login function
        elif choice == "3":                           # If user chooses 3
            print("Exiting program... Goodbye!")      # Show exit message
            break                                     # Stop the loop and end program
        else:
            print("Invalid option, please try again.\n")  # Handle invalid input

# Start program from here
if __name__ == "__main__":                            # This line makes sure main runs first
    main()                                            # Run the main program