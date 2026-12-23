from datetime import datetime
from datetime import date
import datetime
def show_menu():
    print('\nYou may select one of the following: ')
    print('1. List available cars ')
    print('2. Rent a car ')
    print('3. Return a car ')
    print('4. Count the money ')
    print('5. Exit')
    choice = input('What is your selection: ')
    return choice

def view_list():
    fileVeh = open('vehicles.txt', 'r')
    fileRented = open('rentedVehicles.txt', 'r')
    line_1 = fileVeh.readlines()
    line_2 = fileRented.readlines()
    if not line_1:
        print('No tasks available.')
    else:
        print('The following cars are available: ')
        for i in line_1:
            a = i.strip().split(',')
            if len(a) == 4:
                print(f'* Reg. nr: {a[0]}, {a[1]}, Price per day: {a[2]}, \n'
                      f'Properties: {a[3]}')
            elif len(a) == 5:
                print(f'* Reg. nr: {a[0]}, {a[1]}, Price per day: {a[2]}, \n'
                      f'Properties: {a[3]}, {a[4]}')
            elif len(a) == 6:
                print(f'* Reg. nr: {a[0]}, {a[1]}, Price per day: {a[2]}, \n'
                      f'Properties: {a[3]}, {a[4]}, {a[5]}')
def valEmail():
    email_address = str(input('Enter your email address: \n'))
    email = email_address.strip().lower()
    if '@' not in email:
        print('Invalid email.')
        valEmail()
    elif '.com' not in email[-4:]:
        print('Invalid email.')
        valEmail()
    else:
        print('Hello')
        print('You rented a car')
        show_menu()


def valName():
    first_name = str(input('Enter the first name of the customer \n'))
    last_name = str(input('Enter the last name of the customer \n'))
    if first_name[0].isupper() and last_name[0].isupper():
        return valEmail()
    else:
        print('Name must start with capital letters. Please try again.')
        valName()



def valDate():
    day = (input('Please enter your birthday in the form YYYY/MM/DD: '))
    try:
        birthdate = datetime.datetime.strptime(day, '%Y/%m/%d')
        today = datetime.date.today()
        age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
        if age < 18:
            print('You are too young to rent a car, sorry!')
        elif age > 75 :
            print('You are too old to rent a car, sorry!')
        else:
            print('Age OK')
            valName()
    except ValueError:
        print('Invalid Date. Try Again.')
        valDate()


def rent_car():
    available_cars = []
    rented_Vehicle = []
    reg_num = input('Give the register number of the car you want to rent: ')
    fileRented = open('rentedVehicles.txt', 'r')
    fileVeh = open('vehicles.txt', 'r')
    line_1 = fileVeh.readlines()
    line_2 = fileRented.readlines()
    for i in line_1:
        a = i.strip().split(',')
        available_cars.append(a[0])
        for j in line_2:
            b = j.strip().split(',')
            rented_Vehicle.append(b[0])
        if reg_num in available_cars and reg_num not in rented_Vehicle:
            valDate()
        elif reg_num in available_cars and reg_num in rented_Vehicle:
            print('This car is rented.')
            rent_car()
        elif reg_num not in available_cars and reg_num not in rented_Vehicle:
            print('Invalid choice. Please try again.')
            rent_car()



def returnCar():
    date_of_rent = []
    money = []
    non_rented_vehicle = []
    rented_vehicle = []
    reg_num_rented = input('Give the register number of the car you want to return: ')
    fileRentedVeh = open('rentedVehicles.txt', 'r')
    fileVeh = open('vehicles.txt', 'r')
    line_1 = fileRentedVeh.readlines()
    line_2 = fileVeh.readlines()
    for i in line_1:
        a = i.strip().split(',')
        rented_vehicle.append(a[0])
        date_of_rent.append(a[2])
    for j in line_2:
        b = j.strip().split(',')
        non_rented_vehicle.append(b[0])
        money.append(b[2])
    if reg_num_rented not in non_rented_vehicle:
        print('Car doesnt exist.')
    elif reg_num_rented not in rented_vehicle:
        print('Car is not rented')
    elif reg_num_rented in rented_vehicle and non_rented_vehicle:
        if reg_num_rented in line_1[0]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[0])
            date_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_rent).days
            rent_total = int(money[14]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
        elif reg_num_rented in line_1[1]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[1])
            date_of_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_of_rent).days
            rent_total = int(money[9]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
        elif reg_num_rented in line_1[2]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[2])
            date_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_rent).days
            rent_total = int(money[5]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
        elif reg_num_rented in line_1[3]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[3])
            date_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_rent).days
            rent_total = int(money[6]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
        elif reg_num_rented in line_1[4]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[4])
            date_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_rent).days
            rent_total = int(money[7]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
        elif reg_num_rented in line_1[5]:
            date_today = datetime.datetime.now()
            date_rent_str = str(date_of_rent[5])
            date_rent = datetime.datetime.strptime(date_rent_str, '%d/%m/%Y %H:%M')
            date_total = (date_today - date_rent).days
            rent_total = int(money[3]) * int(date_total)
            print(f'The rent lasted {date_total} days and the cost is {rent_total}')
    else:
        print('Invalid choice')
def calculate_money():
    date_of_rent = []
    money = []
    fileRentedVeh = open('rentedVehicles.txt', 'r')
    fileVeh = open('vehicles.txt', 'r')
    line_1 = fileRentedVeh.readlines()
    line_2 = fileVeh.readlines()
    for i in line_1:
        a = i.strip().split(',')
        date_of_rent.append(a[2])
    for j in line_2:
        b = j.strip().split(',')
        money.append(b[2])
    date_today = datetime.datetime.now()
    date_rent_str_1 = str(date_of_rent[0])
    date_rent = datetime.datetime.strptime(date_rent_str_1, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_1 = int(money[14]) * int(date_total)
    date_rent_str_2 = str(date_of_rent[1])
    date_rent = datetime.datetime.strptime(date_rent_str_2, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_2 = int(money[9]) * int(date_total)
    date_rent_str_3 = str(date_of_rent[2])
    date_rent = datetime.datetime.strptime(date_rent_str_3, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_3 = int(money[5]) * int(date_total)
    date_rent_str_4 = str(date_of_rent[3])
    date_rent = datetime.datetime.strptime(date_rent_str_4, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_4 = int(money[6]) * int(date_total)
    date_rent_str_5 = str(date_of_rent[4])
    date_rent = datetime.datetime.strptime(date_rent_str_5, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_5 = int(money[7]) * int(date_total)
    date_rent_str_6 = str(date_of_rent[5])
    date_rent = datetime.datetime.strptime(date_rent_str_6, '%d/%m/%Y %H:%M')
    date_total = (date_today - date_rent).days
    rent_total_6 = int(money[3]) * int(date_total)
    rent_total_money = int(rent_total_1) + int(rent_total_2) + int(rent_total_3) + int(rent_total_4) + int(rent_total_5) + int(rent_total_6)
    print(f'The total amount of money is {rent_total_money}')


def main():
    while True:
        choice = show_menu()
        if choice == '1':
            view_list()
        elif choice == '2':
            rent_car()
        elif choice == '3':
            returnCar()
        elif choice == '4':
            calculate_money()
        elif choice == '5':
            print('Goodbye!')
            break
        else:
            print('Invalid Choice. Please Try Again.')

if __name__ == '__main__':
    main()

