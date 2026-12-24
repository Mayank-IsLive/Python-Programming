# Loops In Python 
#  Only Two Loops in Python 
#  FOR LOOP and WHILE LOOP 

# before that learn Range function

# range()  used in for loops 

a = range(1,21,1)
for i in a:
    print(i)
    
for i in range(101):
    print(i)
    
# Reverse Negative loops

for i in range(16,0,-1):
    print(i)
    
for i in range(-5,-16,-1):
    print(i)


# Printing table of 5  
num = int(input("Enter Number to Print table : "))
for i in range(num,(num*10) + 1,num):
    print(i)