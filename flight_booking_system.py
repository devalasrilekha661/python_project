import uuid

# -------------------- Flight Class --------------------
class Flight:
    def __init__(self, flight_no, source, destination, total_seats):
        self.flight_no = flight_no
        self.source = source
        self.destination = destination
        self.total_seats = total_seats
        self.available_seats = total_seats

    def book_seat(self):
        if self.available_seats > 0:
            self.available_seats -= 1
            return True
        return False

    def __str__(self):
        return f"{self.flight_no} | {self.source} → {self.destination} | Available Seats: {self.available_seats}"


# -------------------- Passenger Class --------------------
class Passenger:
    def __init__(self, name, age, passport_no):
        self.name = name
        self.age = age
        self.passport_no = passport_no

    def __str__(self):
        return f"{self.name} | Age: {self.age} | Passport: {self.passport_no}"


# -------------------- Booking Class --------------------
class Booking:
    def __init__(self, passenger, flight):
        self.booking_id = str(uuid.uuid4())[:8]
        self.passenger = passenger
        self.flight = flight

    def __str__(self):
        return f"Booking ID: {self.booking_id}\nPassenger: {self.passenger}\nFlight: {self.flight.flight_no}"


# -------------------- Main System --------------------
class FlightBookingSystem:
    def __init__(self):
        self.flights = []
        self.bookings = []

    def add_flight(self):
        flight_no = input("Enter Flight Number: ")
        source = input("Enter Source: ")
        destination = input("Enter Destination: ")
        seats = int(input("Enter Total Seats: "))

        flight = Flight(flight_no, source, destination, seats)
        self.flights.append(flight)
        print("✅ Flight added successfully!\n")

    def view_flights(self):
        if not self.flights:
            print("No flights available.\n")
            return

        for i, flight in enumerate(self.flights):
            print(f"{i + 1}. {flight}")
        print()

    def book_ticket(self):
        if not self.flights:
            print("No flights available.\n")
            return

        self.view_flights()
        choice = int(input("Select Flight Number: ")) - 1

        if choice < 0 or choice >= len(self.flights):
            print("Invalid choice!\n")
            return

        flight = self.flights[choice]

        if not flight.book_seat():
            print("❌ No seats available!\n")
            return

        name = input("Enter Passenger Name: ")
        age = int(input("Enter Age: "))
        passport = input("Enter Passport Number: ")

        passenger = Passenger(name, age, passport)
        booking = Booking(passenger, flight)
        self.bookings.append(booking)

        print("🎉 Ticket Booked Successfully!")
        print(booking)
        print()

    def view_bookings(self):
        if not self.bookings:
            print("No bookings found.\n")
            return

        for booking in self.bookings:
            print(booking)
            print("-" * 40)

    def run(self):
        while True:
            print("====== Flight Booking System ======")
            print("1. Add Flight")
            print("2. View Flights")
            print("3. Book Ticket")
            print("4. View Bookings")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_flight()
            elif choice == "2":
                self.view_flights()
            elif choice == "3":
                self.book_ticket()
            elif choice == "4":
                self.view_bookings()
            elif choice == "5":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice! Try again.\n")


# -------------------- Run Program --------------------
if __name__ == "__main__":
    system = FlightBookingSystem()
    system.run()