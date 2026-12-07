countries = [
    {'name':'Poland', 'population':37563071 },
    {'name':'Germany', 'population':83467117 },
    {'name':'France', 'population':68605616 },
    {'name':'Hungary', 'population':9489000 },
    {'name':'Belgium', 'population':11825551 }
]

print(f'{'COUNTRY':<10} {'POPULATION'}')
for country in countries:
    print(f'{country['name']:<10} {country['population']}')