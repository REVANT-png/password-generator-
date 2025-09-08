import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
user_password =[]
print("how many alphabets do you want in password :")
number_of_letter = int(input(" "))
print("how many numbers do you want in password :")
number_in_password = int(input(" "))
print("how many symbols do you want in password :")
number_of_symbols = int(input(" "))
d = len(letters)

# print(d)
# rndom_nmbr = random.randint(0,2)
#  if rndom_nmbr==0:
for passw in range(0,number_of_letter):
    #  if rndom_nmbr==0:
      passw = random.choices(letters)
      user_password = user_password+passw
    #  if rndom_nmbr==1:
for passw in range(0,number_in_password):
    #  if rndom_nmbr==1:
        passw = random.choices(numbers)
        user_password = user_password+passw
for passw in range(0,number_of_symbols):
    #  if rndom_nmbr==2:
         passw = random.choices(symbols)
         user_password = user_password+passw

random.shuffle(user_password)
result =  "".join(user_password)

print("your password is ",result)

#shuffle is in random that shufffles and to choices is for list and choixe to concatenate to string
# to join all list to single string use "".join(variable that contain list )
#  if need space between lists use" ".join()