from read import *
from operation import *
# Function to display a welcome message
def welcome_message():
    print("\n\n")
    print("\t\t\t\t\t\t  Techno Property Nepal")
    print("\n")
    print("\t\t\t\t\tPutali Sadak, Kathamndu | phone no: 9876543210")
    print("\n")
    print("|" + "-" * 115 + "|")
    print("\t\t\t\t\tWelcome to the system.")
    print("|" + "-" * 115 + "|")
    print("\t\t\t\tPlease choose from the options provided.")
    print("|" + "-" * 115 + "|")
    print("\n")
# Function to display options for operations
def display():
    print("Below are the available options:")
    print("1. Rent a land")
    print("2. Return a land")
    print("3. Exit\n")
# Function to handle invalid input exceptions
def invalid_input():
    print("Please provide valid data.")
# Main function
def main():
    welcome_message()
    display()
    # Get customer details
    while True:
        try:
            name = input("Enter your name: ")
            if not name.replace(" ", "").isalpha(): 
                raise ValueError("Please enter your name without special characters.")
            break
        except ValueError as e:
            print("Error:", e)
    while True:
        try:
            number = int(input("Enter your phone number: "))
            break
        except ValueError:
            print("Please enter your phone number.")
    # Handle user choice
    while True:
        print("Choose any option to be continue")
        while True:
            try:
                option = int(input("Choose an option: "))
                break
            except ValueError:
                invalid_input()
                display()      
        if option == 1:
            rent_land(name, number)
        elif option == 2:
            return_land(name, number)
        elif option == 3:
            print('Thank you for using our system')
            break
        else:
            print("Please enter a valid number")
if __name__ == "__main__":
    main()