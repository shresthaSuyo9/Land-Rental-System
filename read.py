def land_read(fname):
    land = []
    try:
        with open(fname, 'r') as file:
            for line in file:
                data = line.strip().split(',')
                kitta, city, direction, area, price, status = data
                information = [kitta, city, direction, area, price, status]
                land.append(information)
        return land
    except FileNotFoundError:
        print(print("The file {} cannot be found".format(fname)))
        return []

def land_table():
    lst = land_read('land.txt')
    print("|" + "-" * 115 + "|")
    print("|" + "-" * 54 + "LAND TABLE" + "-" * 51 + "|")
    print("|" + "-" * 115 + "|")
    print("kitta no \t\tdistrict name \t\tdirection \t\t aana \t\t price \t\tstatus")
    print("|" + "-" * 115 + "|")
    for items in lst:
        if 'Available' in items[5]:
            kitta_spacing = '\t' * (3 - len(items[0]) // 8)
            city_spacing = '\t' * (3 - len(items[1]) // 8)
            price_spacing = '\t' * (2 - len(items[4]) // 8)
            print(items[0] + kitta_spacing + items[1] + city_spacing + items[2] + "\t\t\t" + items[3] + "\t\t" + items[4] + price_spacing + items[5] + "\n")

