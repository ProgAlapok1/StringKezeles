text = str(input("Add meg a kódolni kívánt üzenetet: "))

for i in range(len(text)):
	print(ord(text[i]), end=" ")
