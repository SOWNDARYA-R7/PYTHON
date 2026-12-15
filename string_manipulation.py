# Intialize a new String

Student_name = "SownDarya"

# String MAnupulation build-in
# to get lower case of string
print(Student_name.lower()) #sowndarya

# to get upper case of string
print(Student_name.upper()) #SOWNDARYA

# to get capitalized case of string
print(Student_name.capitalize()) #Sowndarya

# to get length of the string
print(len(Student_name))

#when we use single quotes inside double quotes
#  or vice versa we don't need to use escape character
s = '''I'm a 
Geek'''
print(s)

#Strings are indexed sequences. 
# Positive indices start at 0 from the left,
#  negative indices start at -1 from the right 
Language = "Python"

#end val is exclusive
print(Language[0])  # P
print(Language[-1]) # n
print(Language[1:4]) # yth
print(Language[1:])  # ython
print(Language[:4])  # Pyth
print(Language[:])  # Python
print(Language[::2]) # Pto
print(Language[::-1]) # nohtyP
print(Language[-2:-1]) #o

# concatenation of strings
first_name = "SownDarya"
last_name = "Ramraj"
print(first_name + " " + last_name) #SownDarya Ramraj

#Replecation of string
word = "found you "
print(word*3)

#real time example
mobile = "9955486221"
masked = mobile[:2] + "******" + mobile[-2:]

#[:2] -> first two numbers (0 to 2)(2-exclusion)
#[-2:] -> last two numbers (n to n-2)(inclusion)
print(masked)
#99******21

#title() will formate the sentence 
# by making every first letter uppercase and others lowercase
song = "shape OF you"
artist = "SOWNDARYA r"
formatted = f"{song.title()} - {artist.title()}"
print(formatted)

#ex - 3(replace buildin)
location = "coimbatore"
fixed_location = location.replace("coimbatore","chennai")
print(fixed_location)

#ex - 4(take only particular words)
message = "Your uber booking id is: UB12345. Please keep it safe"
booking_id = message.split(":")[1].split(".")[0].strip()

# demiliter means the character which is used to split the string
# here : is the demiliter to split the string and get the second part of the string
# . is the demiliter to split the string and get the first part of the string
#strip() will remove the leading and trailing spaces
print(booking_id)

# in operator used to check if a substring is present in a string or not
promo_msg = "use zomoto100 to get 100 off on your first order"
if("zomato100" in promo_msg):
    print("Promocode is found")

#to find the index position of word or substring
feedback = "the driver was polite and the ride was smooth"
print("Position of polite is: ", feedback.find("polite"))

# To get the first char of firstname and first char of last name
name = "SOwndarya ramraj"

#single line for loop 
#logic first then loop
initials = ([word[0].upper() for word in name.split()])
print(initials)

#need it as a string not a list
initials = "".join([word[0].upper() for word in name.split()])
print(initials)

#strip() will remove the leading and trailing spaces
dirty_input="   airport   "
clean = dirty_input.strip()
print(dirty_input)
print(clean)

#length of sentence without spaces
#this taks word as one character
sentence = "the trip was amazing and the car was clean"
word_count = len(sentence.split(" "))
print(word_count)