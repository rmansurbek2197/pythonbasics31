class Driver:
    def __init__(self, name, car_number):
        self.name = name
        self.car_number = car_number

class Rider:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

class Ride:
    def __init__(self, driver, rider, start_location, end_location):
        self.driver = driver
        self.rider = rider
        self.start_location = start_location
        self.end_location = end_location

class Payment:
    def __init__(self, ride, amount):
        self.ride = ride
        self.amount = amount

class TaxiBookingSystem:
    def __init__(self):
        self.drivers = []
        self.riders = []
        self.rides = []
        self.payments = []

    def add_driver(self, driver):
        self.drivers.append(driver)

    def add_rider(self, rider):
        self.riders.append(rider)

    def book_ride(self, driver, rider, start_location, end_location):
        ride = Ride(driver, rider, start_location, end_location)
        self.rides.append(ride)
        return ride

    def make_payment(self, ride, amount):
        payment = Payment(ride, amount)
        self.payments.append(payment)
        return payment

    def get_all_drivers(self):
        return self.drivers

    def get_all_riders(self):
        return self.riders

    def get_all_rides(self):
        return self.rides

    def get_all_payments(self):
        return self.payments

taxi_booking_system = TaxiBookingSystem()

driver1 = Driver("John Doe", "ABC123")
driver2 = Driver("Jane Doe", "DEF456")

rider1 = Rider("Bob Smith", "1234567890")
rider2 = Rider("Alice Johnson", "9876543210")

taxi_booking_system.add_driver(driver1)
taxi_booking_system.add_driver(driver2)

taxi_booking_system.add_rider(rider1)
taxi_booking_system.add_rider(rider2)

ride1 = taxi_booking_system.book_ride(driver1, rider1, "New York", "Los Angeles")
ride2 = taxi_booking_system.book_ride(driver2, rider2, "Chicago", "Houston")

payment1 = taxi_booking_system.make_payment(ride1, 100)
payment2 = taxi_booking_system.make_payment(ride2, 200)

print(taxi_booking_system.get_all_drivers())
print(taxi_booking_system.get_all_riders())
print(taxi_booking_system.get_all_rides())
print(taxi_booking_system.get_all_payments())