import re

num = input("szam: ")
#regex csak stringet tud kezelni

while( not re.match("[0.-9.]+$", num)): #$ pontos egyezes, 0.-9. lebegopontos
	print("hiba!!44!!!")
	num = input("szam: ")


print("rembe")
#numconv = int(num)
#print(type(numconv))
