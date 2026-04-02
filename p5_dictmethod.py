#dict method
marks ={
    "Ayushi": 56,
    "Swati": 85,
    "Jack": 99 #yaha pe 0:"Jack bhi ho sakta hai ham yaha "jack": 99 yani ki string bhi rakh sakte jack ki jagah aur 0:"jack" yani ki int bhi likh sakte.
}
#print(marks["Ayushi"])
print(marks.items()) # ye sabhi key value pairs ko tuple me dega yani ki (key,value) ki form me dega.
print(marks.keys()) # ye sabhi keys ko dega yani ki sirf key dega.
print(marks.values()) # ye sabhi values ko dega yani ki sirf value dega.
print(marks.get("Ayushi")) # ye Ayushi ki value dega jo 56 hai.
print(marks.get("Ayushi", 0)) # ye Ayushi ki value dega jo 56 hai. agar Ayushi nahi hoti to 0 dega.
print(marks.update({"Ayushi": 60})) # ye Ayushi ki value ko update karega jo 56 hai. yani ki ab Ayushi ki value 60 ho jayegi. aur ye isiliye qki dict mutable hoti hai.
print(marks) # ye sabhi key value pairs ko dega yani ki (key,value) ki form me dega.

# ------difference between -----
#print(marks.get("Ayushi")) and print(marks["Ayushi"]) # ye dono same hai lekin agar Ayushi nahi hoti to get me 0 dega aur [] me error dega.
# yani ki get me default value de sakte hai agar key nahi hoti to.
# marks["Ayushi"] = 60 # ye Ayushi ki value ko update karega jo 56 hai. yani ki ab Ayushi ki value 60 ho jayegi. aur ye isiliye qki dict mutable hoti hai.
