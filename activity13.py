#Write a python program that accepts an integer number as age

name = input("Input name ------> ")
age = int(input("Input age ------> "))

print("Hello,", name, "That age is considered as a:")
if age >=1 and age <= 5:
	print("Infant")

elif age >= 6 and age <=12:
	print("Kid")

elif age >= 13 and age <= 19:
	print("Teenager")

elif age >=20 and age <= 29:
	print("Early Adulthood")

elif age >=30 and age <= 48:
	print("Adult")

elif age >=49 and age <= 59:
	print("Advance Adult")

elif age >=60:
	print("Senior")

elif age >= 150:
	print("Vampire")
else:
	print("Invalid")
