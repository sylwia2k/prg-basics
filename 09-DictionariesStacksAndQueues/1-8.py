price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

total_before=0
total_after=0
discount=0
for name, price in price_list.items():
    print(f'{name}: {price}')
    total_before += price
    print(total_before)
    discount=price*0.9
    price_list[price] = round(discount,2)
    print(f'{name}: {price}')
    total_after += price
    print(total_after)
