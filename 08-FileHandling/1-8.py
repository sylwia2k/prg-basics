with open('08-FileHandling/pets.txt') as file:
    text = file.read()
    x = text.split()
    print(len(x))