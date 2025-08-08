from read import *
from datetime import date

def invoice_rent(lst, id, duration):
    if lst:
        print("Not empty")
    else:
        print("Empty")
    land_read('land.txt')
    print('-'*60)
    print('\t'*2 + ' Thank you for Renting')
    print('-'*60)
    fine = 0
    with open(str(id) + "_invoice.txt", 'a') as file:
        print("+" + "-" * 115 + "+\n")

        print("+" + "-" * 48 + " LAND TABLE " + "-" * 48 + "+\n")
        print("+" + "-" * 115 + "+\n")

        print("kitta no \tdistrict name \t\tdirection \t aana \t\t price \n")
        print("+" + "-" * 115 + "+\n")

        file.write("+" + "-" * 115 + "+\n")
        file.write("+" + "-" * 48 + " LAND TABLE " + "-" * 48 + "+\n")
        file.write("+" + "-" * 115 + "+\n")
        file.write("kitta no\tdistrict name \t\tdirection \t aana \t price \n")
        file.write("+" + "-" * 115 + "+\n")
        for items in lst:
            price = int(items[4])
            fine = fine + (price * duration)
            print(items[0] + '\t\t' + items[1] + '\t\t\t' + items[2] + '\t\t' + items[3] + '\t\t' + items[4] + '\n')
            print("+" + "-" * 115 + "+\n")

            file.write(items[0] + '\t\t' + items[1] + '\t\t' + items[2] + '\t\t' + items[3] + '\t' + items[4] + '\n')
            file.write("+" + "-" * 115 + "+\n")
        file.write('\t\t' + 'Your total amount is: ' + str(fine) + 'Rs' + '\n')
        print('\t\t' + 'Your total amount is: ' + str(fine) + 'Rs' + '\n')

def invoice_return(lst, id, duration, name, number):
    if lst:
        print("Not empty")
    else:
        print("Empty")
    land_read('land.txt')
    print('-' * 80)
    print('\t' + ' Thank you for Returning.')
    print('-' * 80)
    fine = 0
    with open(str(id) + "_invoice.txt", 'a') as file:
        print("+" + "-" * 115 + "+\n")
        print("+" + "-" * 115 + "+\n")

        print("+" + "-" * 115 + "+\n")

        print("kitta no \tdistrict name \t\tdirection \t aana \t\t price \n")
        print("+" + "-" * 115 + "+\n")

        file.write("+" + "-" * 115 + "+\n")
        file.write("+" + "-" * 115 + "+\n")
        file.write("+" + "-" * 115 + "+\n")
        file.write("kitta no \tdistrict name \t\tdirection \t aana \t price \n")
        file.write("+" + "-" * 115 + "+\n")
        for items in lst:
            price = int(items[4])
            fine = fine + (price * duration)
            print(items[0] + '\t\t' + items[1] + '\t\t\t' + items[2] + '\t\t' + items[3] + '\t\t' + items[4] + '\n')
            print("+" + "-" * 115 + "+\n")

            file.write(items[0] + '\t\t\t' + items[1] + '\t\t\t' + items[2] + '\t\t\t' + items[3] + '\t\t' + items[4] + '\n')
            file.write("+" + "-" * 115 + "+\n")
        total_amount = fine + (fine * 0.1)  # Adding 10% fine to the total amount
        file.write('\t\t' + 'Your total (including 10% fine) is: ' + str(total_amount) + 'Rs' + '\n')
        print('\t\t' + 'Your total (including 10% fine) is: ' + str(total_amount) + 'Rs' + '\n')

def writes(fileName, status, kitta):
    with open(fileName, 'r') as file:
        lines = file.readlines()

    with open(fileName, 'w') as file:
        for line in lines:
            line_data = line.strip().split(',')
            if int(line_data[0]) == kitta:
                line_data[5] = status
                line = ','.join(line_data) + '\n'
            file.write(line)