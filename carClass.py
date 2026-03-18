class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.fuel_level = 100.0
        self.is_running = False

    def display_info(self):
        status = "Running" if self.is_running else "Off"
        print("--- Car Statistics ---")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Fuel Level: {self.fuel_level}")
        print(f"Engine Status: {status}")
        print("----------------------")

    def start_engine(self):
        self.is_running = True
        print(f"Message: The engine for the {self.brand} has been started.")

    def drive(self, distance):
        if not self.is_running:
            print(f"Error: The {self.brand} cannot drive. The engine is off.")
            return

        fuel_required = distance / 10
        if self.fuel_level >= fuel_required:
            self.fuel_level -= fuel_required
            print(f"Success: Drove {distance} units. Fuel consumed: {fuel_required}")
        else:
            print("Error: Insufficient fuel for this distance.")

# Part 2: Testing
car_1 = Car("Ford", "Mustang", 1969)
car_2 = Car("Tesla", "Model 3", 2023)

car_1.display_info()
car_1.start_engine()
car_1.drive(150) # Should reduce fuel by 15
car_1.display_info()

# Bonus: Function for dynamic creation
def create_car_list():
    car_inventory = []
    
    try:
        selection = input("How many cars do you want to add? ")
        count = int(selection)
        
        for i in range(count):
            print(f"Data entry for Car {i+1}:")
            u_brand = input("Enter Brand: ")
            u_model = input("Enter Model: ")
            u_year = input("Enter Year: ")
            
            new_car = Car(u_brand, u_model, u_year)
            car_inventory.append(new_car)
            
        print("Finalizing Inventory...")
        for car in car_inventory:
            car.display_info()
            
    except ValueError:
        print("Error: Please enter a valid number for the car count.")

create_car_list()