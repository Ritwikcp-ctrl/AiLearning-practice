name = input("Enter your full name : ")
phone_number = input("Enter your phone number : ")

result = len(name) # return the length of name string

result = name.find("r") # position from first ocuurence of given character
result = name.rfind("r") # position from last occurence of given 
result = name.capitalize() # makes the first letter of given string capital or upper case.
result = name.upper() # makes all the letter in uppercase.
result = name.lower() # makes all the letter in lower case
result = name.isdigit() #returns bool is digit or not
result = name.isalpha() # returns bool , all should be alphabets, not even space 

result = phone_number.count("-")
result = phone_number.replace("-", " ") #in phone number replace - to space .
print(result)