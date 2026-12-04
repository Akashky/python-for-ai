def greet():
    print("Hello, World!")

greet()

def send_email():
    pass

def check_weather():
    temperature = 25  # Placeholder for actual weather data
    if temperature > 30:
        print("It's hot outside!")
    else:
        print("The weather is pleasant.")
    return temperature

check_weather()


def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(5, 10)
print(f"The area is: {result}")

result1 = calculate_area(7, 3)
print(f"The area is: {result1}")

def greet_user(fname="John", lname="Doe"):
    print(f"Hello, {fname} {lname}!")

greet_user("Alice", "Johnson")


#Local and global variables in functions:

def calculate_tax(price):
    tax_rate = 0.1  # Local variable
    tax = price * tax_rate
    return tax
calculate_tax(100)  # This will return 10.0

'''
tax_rate 
is a local variable and cannot be accessed outside the function. If you try to print(tax_rate) here, it will raise a NameError.
'''