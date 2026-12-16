age = 17  # int
price = 18.65  # float
name = "Slava"  # str
is_name = True  # bool
fruits = ["apple", "banana", "cherry"]  # list
colors = ('red', 'green', 'blue')  # tuple
student = {"name": "Slava", "age": 17, "price": 18.65, "color": "red"}  # dict
score = {2, 6, 7, 8, 2}  # set
print(type(score))
print(type(student))

#     --------------String--------------------
str1 = 'Slava'
str2 = " Slava"
str3 = "My name is Slava: \"Hello\""
str4 = "My name is Slava: \nHello"
str5 = str1 + " " + str4
print(type(str1))
print(type(str2))
print(str3 + str2)
long_str = "mama " * 10
print(long_str)

city = "London"
temperature = 29.9
print(f"Today's in {city} temperature is {temperature} degrees celsius")

text = "My name is {}, and I live in {}".format(str1, city)
print(text)

word = "Privet"
print(word[0])
print(word[4])
print(word[2:5])
print(word[2:])
print(word[:4])
print(word[1:len(word)])  # = print(word[2:])
print(word[-2])
print(word[::-1])
print(word[::1])

# -----------
text2 = " I like swimming. "
text3 = " i like swimming. "
print(text2.lower())
print(text2.upper())
print(text3.capitalize())
print(text3.title())

print(text2.strip())
print(text2.lstrip())
print(text2.rstrip())
print(text2.rstrip().replace("swimming.", "running."))

parts = text3.strip().split()
print(parts)

print(" , ".join(parts))
print(" + ".join(parts))

print("12345678".isdigit())
print("12345678".isalpha())

print("asdfgd".isalpha())

