number = 123456789
text = "Szöveg"
number02 = 20.12342400325

print("{}".format(number))
print("{:15}".format(number)) #szelesseg
print("{:<15}".format(number))#jobbra igazitas
print("{:_>15}".format(number))#balra igazitas + feltoltes
print("{:0^15}".format(number))#kozepre igazitas + vezetonullak

#format nem foglalkozik tipusokkal
print("szöveg: {0}, szam: {1}".format(text,number))
print("lebegopontos szam: {:^15.2f}".format(number02)) #2f : 2 tizedesjegy, floatrol van szo
print("Ezres tagolas: {:,d}".format(number)) #,d ezredes tagolas vesszovel
