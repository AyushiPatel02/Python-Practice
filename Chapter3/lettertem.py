#Write a program to  fill in a letter template giveen below with name and date.
#letter ='''
#       Dear <|Name|>,
#       You are selected!
#       <|Date|>
#        '''


letter =''' Dear <|Name|>,
           You are selected!
           <|Date|> '''

print(letter.replace("<|Name|>","Ayushi").replace("<|Date|>", "2 June 2003"))


#user se input leene wla

letter = '''Dear <|Name|>,
           You are selected!
           <|Date|>'''

name = input("Enter your name: ")
date = input("Enter the date: ")

letter = letter.replace("<|Name|>", name).replace("<|Date|>", date)

print("\nFinal Letter:")
print(letter)
