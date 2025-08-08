from read import *
from write import *
from datetime import datetime

def print_welcome_message():
    print("|" + "-" * 115 + "|")
    print("|" + "-" * 40 + "Welcome to Techno Property pvt.ltd" + "-" * 41 + "|")
    print("|" + "-" * 115 + "|")

def rent_land(name, number):
    print_welcome_message()
    lst = land_read('land.txt')
    land_table()
    id = number + int(datetime.now().timestamp())
    rented_land = []

    while True:
        try:
            kitta_num = int(input('Enter the kitta number that you want to rent: '))
            if kitta_num < 0:
                raise ValueError("Kitta number cannot be negative.")
            if kitta_num not in [101, 102, 103]:
                raise ValueError("Invalid kitta number")
            duration = int(input('Enter the duration in months: '))
            
            for items in lst:
                print(items)
                print(kitta_num)
                if kitta_num == int(items[0]):
                    if items[5] == ' Available':
                        status = ' Not Available'
                        items[5] = 'Not Available'
                        rented_land.append(items)
                        writes('land.txt', status, kitta_num)
                        print("Done")

            choice = input('Do you want to continue? (y/n): ')
            if choice.lower() != 'y':
                invoice_rent(rented_land, id, duration)
                break
        except ValueError as e:
            print("Error:", e)
            print("Please enter valid input.")

def return_land(name, number):
    print_welcome_message()
    lst = land_read('land.txt')
    land_table()
    time = int(datetime.now().timestamp())
    id = number + time
    return_land_list = []

    while True:
        try:
            kitta_num = int(input('Enter the kitta number that you want to return: '))
            if kitta_num < 0:
                raise ValueError("Kitta number cannot be negative.")
            if kitta_num not in [101, 102, 103]:
                raise ValueError("Invalid kitta number. The kitta number must be one of: 101, 102, or 103.")
            rent_duration = int(input('Duration in month that you have rented: '))
            return_duration = int(input('Duration in month you actually returned it on: '))
            difference = return_duration - rent_duration
            duration = return_duration + (difference * 0.10)
            
            for items in lst:
                if kitta_num == int(items[0]):
                    if items[5] == ' Not Available':
                        status = ' Available'
                        items[5] = ' Available'
                        return_land_list.append(items)
                        writes('land.txt', status, kitta_num)
                        print("Done")

            choice = input('Do you want to continue? (y/n): ')
            if choice.lower() != 'y':
                invoice_return(return_land_list, id, duration, name, number)
                break
        except ValueError as e:
            print("Error:", e)
            print("Please enter valid input.")
