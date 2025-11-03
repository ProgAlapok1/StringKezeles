text01 = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Praesent et quam interdum, dignissim lectus ut, facilisis ipsum. Sed porta diam ut sem interdum sagittis. Morbi ultrices metus augue, a pulvinar turpis viverra eget. Nulla fermentum interdum ex quis elementum. Proin convallis fermentum vehicula. In vitae diam tincidunt, varius massa sit amet, feugiat leo. Praesent vehicula mi quis pharetra blandit. Nulla scelerisque viverra hendrerit. Donec molestie est ullamcorper neque faucibus, eget hendrerit nulla condimentum. Maecenas non tempor mi. Donec dignissim posuere est, vitae sagittis mauris pharetra at."

"""print(text[0])
#karakterek nullatol negyig, range nem szamolja bele az utolsot
print(text[ 0:5 ])
#balrol jobbra kell szamolni
print(text[-12:-1])

#konkatenalas, szovegosszefuzes
num1 = 2+2
#szokoz nelkul fuzi ossze
num2 = "2" + "2" 
print(num1)
print(num2)"""

#whitespace vagas
text02 = "_" + " Lorem ipsum dolor sit amet " + "_"
print(text02)

print(text02.lstrip("_ "))
print(text02.rstrip("_ "))
#elejerol es a vegerol 
print(text02.strip("_ "))
print(text02.lstrip("_ ").rstrip("_ "))

#ascii kodok
print(ord("A"))
print(chr(65))

#ascii karakterekbol szavak



