class Vehicle:
    # Initialize the base class with capacity and fare per seat
    def __init__(self, capacity):
        self.capacity = capacity  # Total number of seats
        self.fare_per_seat = 100  # Default fare value

    # Standard fare calculation (capacity * fare per seat)
    def calculate_fare(self):
        return self.capacity * self.fare_per_seat

class Bus(Vehicle):
    # Overriding the calculate_fare method specifically for Bus
    def calculate_fare(self):
        # Get the base fare from the parent (Vehicle) class
        base_fare = super().calculate_fare() 
        # Calculate an additional 10% maintenance charge
        maintenance_charge = base_fare * 0.10 
        # Return the final total fare
        return base_fare + maintenance_charge 

# Example Usage:
school_bus = Bus(capacity=50) # Create a Bus instance with 50 seats
print(f"Total Bus Fare: {school_bus.calculate_fare()}") # Output will be 5500