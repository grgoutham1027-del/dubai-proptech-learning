properties = [
{"name":"marina tower A","price": 2500000,"beds": 3},
{"name":"jbr studio","price": 950000,"beds": 1},
{"name":"downtown duplex","price": 4800000,"beds": 4},
{"name":"palm jumeirah villa","price": 8000000,"beds": 5},
{"name":"buisiness bay tower","price": 1200000,"beds": 2},
{"name":"dubai hills apartment","price": 650000,"beds": 1},
]
for p in properties:  
    print(f"{p['name']} {p['beds']}bed AED{p['price']:,}")
    