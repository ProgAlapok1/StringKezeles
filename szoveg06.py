number = 123456789		 	# %d
text = "Szöveg" 			# %s
number02 = 20.12342400322	# %f

#lekonvertalja a hatterben
print("Első szám: %d" % number)
"""#print("Első szám: %d" % text)
print("Szöveges változó: %s"  % text)
print("Lebegö pontos: %f " % number02)"""

#regi format
#% es betukod koze hogy milyen szelessegben akarom latni
print("Első szám: %15d" % number)
print("Szöveges változó: %s"  % text)
#20 szelesseg .3 tizedes pontossaggal
print("Lebegö pontos: %20.3f " % number02)
