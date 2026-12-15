#Conditional Statements
# Conditional statements are used to control 
# the flow of execution in a program based on specific conditions

# voting system
# if-else
age = 18
if age >= 18:
    print("You can Vote")
else:
    print("You Can't Vote")

# Grade system
#if-elif-else
mark = 75
if mark >= 90:
    print("Grade A")
elif mark >= 70:
    print("grade B")
elif mark >= 50:
    print("Grade c")
else:
    print("Fail")

#multiple conditions
#nested if-else
age = 17
has_lincense = True
if age >= 18:
    if has_lincense == True:
        print("You can drive you bike anywhere")
    else:
        print("Go and get your lincense first")
else:
    print("you are not eligible to ride a bike")

#Ternary operator
age = 20
s = "Adult" if age >= 18 else "Minor"
print(s)

# Match-case

number = 2

match number:
    case 1:
        print("One")
    case 2 | 3:
        print("Two or Three")
    case _:
        print("Other number")