with open('08-FileHandling/countries.txt', 'r') as file:
    for n,line in enumerate(file, start=1):
        print(f"{n}. {line}", end="")