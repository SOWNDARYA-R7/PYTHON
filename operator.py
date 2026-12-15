a = 10
b = 3

#Arithmetic
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a % b)  # Modulus
print(a ** b) # Exponentiation

#Comparison
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to

#Logical 
print(a > b and a < 20)  # Logical AND
print(a > b or a < 5)    # Logical OR
print(not(a > b))        # Logical NOT

#Assignment operators
a -= 5  # Subtract and assign
b += 2  # Add and assign
a *= 3  # Multiply and assign
b /= 2  # Divide and assign
a %= 4  # Modulus and assign


#example
# In a shop they gave a offer if we purchase dress of amount 10000
# 20% discount will be given and if we purchase dress of amount 20000 
# 30% discount will be given

amount = 20000
gst = amount*0.18
total1 = amount + gst
if total1 >= 10000 and total1 < 20000:
    discount = (total1*0.2)
    total2 = total1 - discount
elif total1 >= 20000:
    discount = (total1*0.3)
    total2 = total1 - discount
print("You purchased of amount - ",amount,"Tax = ",gst,"So total amount is ",total1," \nAccourding to the discount your total amount now is :",total2);