import re
#logikai erteket ad vissza (sajat minta alapjan) tilos a szokoz
text = input("szam: ")


if(re.match("[0-9,A-Z,a-z,@]", text)):  #[minta], mivel hasolitsa
#if(re.match("[0-9,A-Z,a-z,@]+", text)):  legalabb 1 karakternek lennie kell
#if(re.match("[0-9,A-Z,a-z,@]*", text)):  elfogadja uresen
	print("egyezik")
	
else:
	print("hiba")	
