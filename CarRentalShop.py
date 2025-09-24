class CarRentalShop:

    """
    CarRentalShop class manages 
    the inventory, pricing, rental and return process of cars.
    """

   
    def __init__(self):
    
        #Initializes the RentalShop with a stock of cars and pricing details
        self.stock = {
            'Hatchback':4,
            'Sedan':4,
            'Suv':3
           }
        
        #Define prices based on Type and Rental Duration (<7 or >=7 days)
        self.prices = {
            'Hatchback': {'less_than_7': 30, '7_or_more':25},
            'Sedan': {'less_than_7': 50, '7_or_more':40},
            'Suv': {'less_than_7': 100, '7_or_more': 90}
            }
        
        #VIP customers special rates
        self.vip_prices = {
            'Hatchback': 20,
            'Sedan': 35,
            'Suv': 80
        }


   
    def display_inventory(self, is_vip=False):
        #Display the current inventory and rental prices

       
        print("Available Cars:")
        for car_type, count in self.stock.items():
            print(f"- {car_type.capitalize()}: {count}")
        
      
        #Display prives based on customer type(regular or VIP)
        if not is_vip:
        
            #Prints prices for each car type
            print("\nPrices:")
            for car_type, prices in self.prices.items():
                print(f"- {car_type.capitalize()}:")
                print(f"  - Less than 7 days: ${prices['less_than_7']}/day")
                print(f"  - 7 days or more: ${prices['7_or_more']}/day")
        
        else:
            #Prints VIP prices
            print("\nVIP Prices:")
            for car_type, price in self.vip_prices.items():
                print(f"- {car_type.capitalize()}: ${price}/day")
    

    def get_available_cars(self):
        #return a list if car types that are current available for rent
        return [car_type for car_type, count in self.stock.items() if count > 0]


    def rent_car(self, car_type, num_days, is_vip=False):
        
        #Processes the rental car
        
        #Checks if user typed a car_type not in stock or not available now
        if car_type not in self.stock or self.stock[car_type] == 0:
               print(f"Sorry, this car type ({car_type.capitalize()}) is currently unavailable")
               return None
        

        #Determines the price based on customer type and duration
        if is_vip:
            price = self.vip_prices[car_type]
            
        else:
            price = self.prices[car_type]['less_than_7'] if num_days < 7 else self.prices[car_type]['7_or_more']

 
        print(f"\nYou have rented a {car_type.capitalize()} car for {num_days} days at a price of ${price} per day. Total: ${price*num_days}\n")
        print("We hope you enjoy our service.\n")
        self.stock[car_type]-=1

        #Return rent details used in return_car function
        return {'car_type': car_type, 'num_days': num_days, 'price': price}
        
        
    
    def return_car(self, rental_info):
       #Handles the return of a rented car and prints a bill

        car_type = rental_info['car_type']
        days = rental_info['num_days']
        price = rental_info['price']

        # Calculate the total cost
        total_cost = days * price

        print("Thank you for using our rental service!\n")
        # Display the bill
        print("\n--- Rental Bill ---")
        print(f"Car Type: {car_type}")
        print(f"Rental Period: {days} days")
        print(f"Rate per Day: ${price}")
        print(f"Total Cost: £{total_cost}\n")

        # Add the car to stock
        self.stock[car_type] += 1
            

    

