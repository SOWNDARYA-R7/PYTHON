#Loop
# Loops are used to execute a block of code repeatedly
#  until a condition is met or 
# all items in a sequence are processed.

# For loop is used to iterate over a sequence 
# (like a list, tuple, dictionary, set, or string) 
# and execute a block of code for each item 
# in the sequence.

n = 4
for i in range(0, n):
    print(i)

#While Loop
# While loop repeatedly executes a block of code 
# as long as the given condition remains true.
#  When the condition becomes false, 
# the line immediately after the loop 
# in the program is executed.

cnt = 0
while (cnt < 3):
    cnt = cnt + 1
    print("Hello Everyone")

#Infinite Loop
# An infinite loop is a loop 
# that continues to execute indefinitely

while (True):
    print("Hello Geek")
    break # to break the infinite loop

#Nested Loop
#A Nested loop is a loop inside another loop. 
# The inner loop executes completely for every
#  iteration of the outer loop.

for k in range(1, 5):
    for j in range(k):
        print(k, end=' ')
    print()

#Jumping statements
#Break Statement(Stops the loop)

for i in range(1, 10):
    if (i == 5):
        break
    print(i, end=' ')
print()

#Continue Statement(Skips the current iteration and 
# moves to the next iteration of the loop)

for i in range(1, 10):
    if (i == 5):
        continue
    print(i, end=' ')
print()

#Pass Statement(Does nothing and can be used as a placeholder)
for i in range(1, 10):
        pass ##Future Implementation