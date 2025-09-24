
class Customer:

    """
    Customer class allows regular customers to inquire about available cars, 
    rent and return cars.
    """

    def __init__(self, car_rental_shop):
        self.rental_shop = car_rental_shop
       
        self.rented_car= None  #keeps track of the currently rented car

    def inquire(self, is_vip=False):
        #Display the available cars and prices
        self.rental_shop.display_inventory(is_vip)

    def rent(self, is_vip=False):
         #Allow customer to rent a car

         
         # Get the list of available cars
        available_cars = self.rental_shop.get_available_cars()
        
        # If no cars are available, print a message and exit
        if not available_cars:
            print("\nSorry, no cars are available for rent at the moment.")
            return None
        
        # Display the available cars
        print("\nAvailable cars for rent:")
        for car in available_cars:
            print(f"- {car.capitalize()} ({self.rental_shop.stock[car]} available)")
       
       
        # Prompt the user to choose a car type and validate input, allowing "back" to return to main menu
        while True:
            car_type = input("\nEnter car type to rent (or type 'back' to return to the main menu): ").capitalize()
            
            if car_type.lower() == 'back':
                return  # Return to main menu
            if car_type in available_cars:
                break
        
            print("\nInvalid choice. Please choose a car from the available list.")

        # Ask for the number of days and validate the input
        while True:
                num_days = input("\nEnter number of days to rent (or type 'back' to return to the main menu): ")
                if (num_days).lower() == 'back':
                    return  # Return to main menu
                
                if int(num_days) > 0:
                    break

                
                
                print("\nPlease enter a valid number greater than 0.")
        
        # Rent the car
        self.rented_car = self.rental_shop.rent_car(car_type, int(num_days),is_vip)

    def return_car(self):
        #Hanldes the return process

        if self.rented_car:
            
            self.rental_shop.return_car(self.rented_car)
            self.rented_car = None  # Reset the rented car after returning
        else:
            print("You have no car to return.\n")  
        
