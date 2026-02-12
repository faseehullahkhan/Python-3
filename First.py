a = 100
print(chr(a))
# chr is to give the chr of the unicode.
b = "F"
print(ord(b))
# ord is to give the unicode of the character
# there are negaitve as well as positive indexing in the python
greet = "hello"
print(greet[0])
print(greet[-1])

# we have slicing as well means to cut a piece from a string , we also give how big the slice should be
greetings = "Hello Class! how are you guys , and welcome everyone"
partOfGreetings = greetings[6:11:1]
print(partOfGreetings)

# Type Conversion
z = 10
print(type(z))
z = str(z)
print(type(z))

name = "Faseeh"
age = 23

print(name , age)
print(f"my name is {name} and my age is {age}")

f = 16
g  = 4

print(f//g) #this will give point free value or an absolute value