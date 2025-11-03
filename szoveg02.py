
text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Praesent et quam interdum, dignissim lectus ut, facilisis ipsum. Sed porta diam ut sem interdum sagittis. Morbi ultrices metus augue, a pulvinar turpis viverra eget. Nulla fermentum interdum ex quis elementum. Proin convallis fermentum vehicula. In vitae diam tincidunt, varius massa sit amet, feugiat leo. Praesent vehicula mi quis pharetra blandit. Nulla scelerisque viverra hendrerit. Donec molestie est ullamcorper neque faucibus, eget hendrerit nulla condimentum. Maecenas non tempor mi. Donec dignissim posuere est, vitae sagittis mauris pharetra at."
text01 = " "

#86 szo 
#ami nem olvashato az whitespace karakter

counter = 0
#megszamlalas tetel
for i in range(len(text)):
	
	print(text[i], end = "")
	if (i % 50 == 0 and i != 0):
		print()
	
#print(" \"a\" betűk száma: ", counter)	
#print(text)

