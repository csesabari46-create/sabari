# Simple Age Calculator

# Function to get user input and calculate future age
def calculate_future_age():
    # Ask for the user's name
    name = input("Hello! What is your name? ")

    # Ask for the user's current age and convert it to an integer
    age = int(input(f"Hi {name}, how old are you? "))

    # Calculate the age in 5 years
    future_age = age + 5

    # Display the result
    print(f"{name}, in 5 years, you will be {future_age} years old!")

# Run the function
if __name__ == "__main__":
    calculate_future_age()
