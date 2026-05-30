from database import connect, add_car, view_cars, rent_car, return_car, view_customers

def menu():
    connect() 
    while True:
        print("\n===== CAR RENTAL MANAGEMENT SYSTEM =====")
        print("1. Add Car")
        print("2. View Cars")
        print("3. Rent a Car")
        print("4. Return a Car")
        print("5. View Customers")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            car_name = input("Enter car name: ")
            car_model = input("Enter car model: ")
            price = int(input("Enter price per day: "))
            add_car(car_name, car_model, price)
            print("Car added successfully!")

        elif choice == "2":
            cars = view_cars()
            print("\n--- Car List ---")
            print("ID | Name | Model | Price/Day | Status")
            for car in cars:
                print(car[0], "|", car[1], "|", car[2], "|", car[3], "|", car[4])

        elif choice == "3":
            customer_name = input("Enter customer name: ")
            phone = input("Enter phone number: ")
            car_id = int(input("Enter Car ID to rent: "))

            if rent_car(customer_name, phone, car_id):
                print("Car rented successfully!")
            else:
                print("Car is not available or invalid Car ID!")

        elif choice == "4":
            car_id = int(input("Enter Car ID to return: "))
            if return_car(car_id):
                print("Car returned successfully!")
            else:
                print("Invalid Car ID!")

        elif choice == "5":
            customers = view_customers()
            print("\n--- Customer Details ---")
            print("ID | Name | Phone | Rented Car")
            for customer in customers:
                print(customer[0], "|", customer[1], "|", customer[2], "|", customer[3])

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    menu() 