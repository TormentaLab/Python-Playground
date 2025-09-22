#Program written to test if/elif/else in Python.
#The user inserts the color of his t-shirt and gets an ironic answer.

print('Which color is the t-shirt you are wearing? ')
color = input('>').strip().lower()

if color == 'red':
    print('Comunist!')
elif color == 'green':
    print('Greta Thunberg fool!')
elif color == 'white':
    print('Religious fanatic bigot! ')
elif color == 'black':
    print('You, fascist!')
elif color == 'yellow':
    print('You look like a submarine!')
elif color == 'blue':
    print('Get ready for the navy!')

else:
    print('HOW THE HECK YOU DRESS???')