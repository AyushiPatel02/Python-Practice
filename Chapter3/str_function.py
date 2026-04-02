#len () function- This function returns the length of the strings. len("Ayushi") returns 6.
name = "Ayushi"
print(len(name)) #tell about length
print(name.endswith("rry")) #its return false bcoz there is noo rry in given string
name = "Harry"
print(name.endswith("rry")) #its return true bcoz there is rry available in the last of string. yaha rry ki jagah kuch bhi le sakte.
print(name.startswith("Ha"))# yaha true return ho raha qki string Ha se start ho rahi.
print(name.capitalize()) #ye SIRF pahle latter ko capital kar dega agar chota  hai  to .
                         
# lower() – Pura string lowercase me convert karta hai
s = "Hello, Python!"
print(s.lower())  # Output: hello, python!
# upper() – Pura string uppercase me convert karta hai
print(s.upper())  # Output: HELLO, PYTHON!
# title() – Har word ke first letter ko capital me convert karta hai
print(s.title())  # Output: Hello, Python!
# strip() – Pura string ke starting aur ending me se spaces ko remove karta hai – Aage aur peeche ke extra spaces hata deta hai
s = "  Hello, Python!  "
print(s.strip())  # Output: "Hello, Python!"
# lstrip() – Pura string ke starting me se spaces ko remove karta hai"
print(s.lstrip())  # Output: "Hello, Python!  "
# rstrip() – Pura string ke ending me se spaces ko remove karta hai
print(s.rstrip())  # Output: "  Hello, Python!"
# split() – String ko split karta hai aur ek list return karta hai
s = "Hello, Python!"
print(s.split())  # Output: ['Hello,', 'Python!']
# replace() – String ke kisi part ko replace karta hai
s = "Hello, Python!"
print(s.replace("Python", "World"))  # Output: Hello, World
# find() – String me kisi substring ko find karta hai
s = "Hello, Python!"
print(s.find("Python"))  # Output: 7
# count() – String me kisi substring ko count karta hai
s = "Hello, Python!"
print(s.count("o"))  # Output: 2
# join() – List ke elements ko join karta hai
l = ["Hello", "Python!"]
print(" ".join(l))  # Output: Hello Python!
# format() – String me variables ko insert karta hai
name = "Harry"
age = 25
print("My name is {} and I am {} years old".format(name, age))  # Output: My name is Harry and I am 25 years old
# isalnum() – String me alphanumeric characters check karta hai
s = "HelloPython"
print(s.isalnum())  # Output: True
# isalpha() – String me alphabets check karta hai
s = "HelloPython"
print(s.isalpha())  # Output: True
# isdigit() – String me digits check karta hai
s = "12345"
print(s.isdigit())  # Output: True
# islower() – String me lowercase characters check karta hai
s = "hello, python!"
print(s.islower())  # Output: True
# isupper() – String me uppercase characters check karta hai
s = "HELLO, PYTHON!"
print(s.isupper())  # Output: True
# join() – List ko wapas ek string bana deta hai
words = ["Hello", "Python", "World"]
print(" ".join(words))  # Output: Hello Python World
# find(substring) – String me kisi word ka position dhoondta ha
s = "Hello, Python!"
print(s.find("Python"))  # Output: 7
print(s.find("Java"))  # Output: -1 (agar nahi mila toh)
# count(substring) – Ek word ya character kitni baar aya hai, ye count karta hai
s = "banana"
print(s.count("a"))  # Output: 3
# startswith() & endswith() – Check karta hai ki string kisi word se start/end ho rahi hai ya nahi
s = "Hello, Python!"
print(s.startswith("Hello"))  # Output: True
print(s.endswith("!"))  # Output: True
# replace(old, new) – Kisi word ko replace karta hai
s = "Hello, Python!"
print(s.replace("Python", "World"))  # Output: Hello, World!


