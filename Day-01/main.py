# print("Namaste India")

name = "Mayank Saraswal"  # allowed
# print(name)
# name = "Mayank" not allowed it become a comment 
# @name = "mayank" # not allowd not special character 
# print(name)

MayankIsLive = "Mayank Saraswal" #Pascal case
mayankIsLive = "Mayank Saraswal" #camelCase
mayank_is_live = "Mayank Saraswal" #snake_case

a = 12 # its a variable containing a numeric value which is called as integer
# -3 -2 -1 0 1 2 3 is all knows as integers

# ============ Float ==============

b = 1.5   #it is a float value
b = 12/3 # any fraction or numeric value which is in the form of p/q is a float number or floating point number
# print(type(b))

# ============= Complex Value =======================
c = 34j #only j no other alphabet only j and j is an imgainary value 

# ================ Strings =====================
# It can store any value. to use it only '' or "" is become string

name = "Mayank 235 fhhs" # it is treated as string and a string can hold anything with no error
# print(name)
# print(name)



#========= string takes extra spaces ==============
""" String takes extra spaces beacause every letter has a unicode or unique code like
    A has a unicode of 65 which is its acsii value every letter or character has a unique unicode
"""
a = "B"
# print(ord(a)) #ord convert any character into unicode


a = 65
# print(chr(a)) # chr convert unicode into character 



#============== Indexing ==================
a = "hello World"
# print(a[-1],a[10])


#=================== String Slicing =================

b = "I love My India"

# slicing main method syntax :- a[start:stop:step]

print(b[-5::1])  # when no value is given to the stop point it takes the default stop point which is the last end



# Truthy and Falsy value   
# there is only 7 falsy values   
""" 1. false
    2. 0
    3. 0.0
    4. ""
    5. []
    6. ()
    7. {}
    
"""