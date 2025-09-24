
from CarRentalShop import CarRentalShop
from Customer import Customer
from VipCustomer import VipCustomer


def main():
 
    shop = CarRentalShop()
 
    print("\n**Welcome to Our Car Rental Service!**\n")
    
    vip_status = input("Are you a VIP customer? (yes/no): ").lower()

    # Assign the appropriate customer type based on the VIP status
    if vip_status == 'yes':
        current_customer = VipCustomer(shop)
    else:
        current_customer = Customer(shop)

    while True:
        print("\n--- Car Rental System ---\n")
        print("1. Rent a car")
        print("2. View available stock")
        print("3. Return a rented car")
        print("4. Exit\n")
        
        choice = input("Enter your choice: ")
        print("\n")

        if choice == '1':
            
            current_customer.rent()

        elif choice =='2':
            current_customer.inquire()

        elif choice == '3':
           current_customer.return_car()

        elif choice == '4':
            print("Thank you for using the Car Rental System. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again. \n*Make sure to enter a NUMBER from the list of choices*\n")   
            continue     

        
        # Ask if the user wants another service or to exit
        another_service = input("\nDo you need another service? Type 'yes' to continue or 'exit' to quit: ").lower()
        if another_service != 'yes':
            print("\n**Thank you for using the Car Rental System. Goodbye!**")
            break



if __name__ == "__main__":
    main()