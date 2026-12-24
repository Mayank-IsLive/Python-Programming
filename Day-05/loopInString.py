
#  For Loop Has 2 Methods On Strings to iterate  

# First Method (Indexing Values)

a = "Mayank"
for i in range(len(a)):
    print(a[i])
    
    
# Second Method (Direct Looping on variable)

b = "Mayank Saraswal"
for i in b:
    print(i)    
    
    
    
# ================= Break and Continue =================
# Break 

for i in range(1,21):
    if i == 15:
        break; # it breaks the loops when reach to 15 and end on 14 no more iteration.
    print(i)


# Continue 

for i in range(1,21):
    if i == 15:
        continue  # it skips the 15 and continue iterating from 16.
    print(i)
    
# Else 

for i in range(1,21):
    if i == 10:
        print("Break is Executed !")
        break
    print(i)
    
else:
    print("Else is Executed !")
    
# another try 
for i in range(1,21):
    if i == 50:
        print("Break is Executed !")
        break
    print(i)
    
else:
    print("Else is Executed !")