#defination of function
def function_name(parameters):
    # function body
    pass  # replace with actual code

#example
def greet():
    print("Hello, Guys")

#calling the function
greet()

#Arguments and Parameters
#Parameters are variables that are defined in the function definition and
#Arguments are the values passed to the function when it is called
def greet(name): #parameter
    print(f"Hello, {name}!")

#calling the function with an argument
greet("Alice") #alice is argument
greet(1) #1 is argument

#no argument, one argument, two argument can used

#Return statement
def add(a, b):
    return a + b

result = add(3, 5) # we can store value only function returns value
print(result)  # Output: 8

#call function from another file

# if name == "main"

# To prevent code from executing during import, use:

def add(a, b):
    return a + b

if __name__ == "__main__":
    print("Hello")
    print(add(3, 5))

# *args
# it is used to pass a variable number of arguments to a function.
# Example calculator function that can take any number of arguments 
# and return their sum

def calculator(*args):
    sum = 0
    for num in args:
        sum += num
    return sum

#**kwargs
#Kwargs is used to pass a variable number of keyword arguments to a function.
# Example function that takes any number of keyword arguments and prints them

def create_profile(**kwargs):
    print("User Profile")
    for key,value in kwargs.items():
        print(f"{key} : {value}")
create_profile(name="sowndarya",age=33, job="data engineer")