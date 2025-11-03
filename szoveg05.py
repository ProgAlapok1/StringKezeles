text = "alma:körte:banán:eper"
sptext = text.split(":")
print(sptext)
#listat ad vissza

for i in range(len(sptext)):
	
	print(sptext[i])
	
for gyumi in sptext:
	
	print(gyumi)
	
if("banán" in sptext):
	print("benne van")		
else:
	print("nincs benne")

#-1 akkor ha nincs benne
print(text.find("banán"))

