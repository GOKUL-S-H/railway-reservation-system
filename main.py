import random

class RailwaySystem:
    def __init__(self, total_seats=50):
        self.total_seats = total_seats
        self.available_seats = total_seats
        self.bookings = {}  # Format: {booking_id: {"name": name, "age": age, "seat_no": seat}}

    def check_availability(self):
        print(f"\n--- Total Seats: {self.total_seats} | Available: {self.available_seats} ---")

    def book_ticket(self):
        if self.available_seats > 0:
            name = input("Enter Passenger Name: ")
            age = input("Enter Passenger Age: ")
            
            booking_id = random.randint(1000, 9999)
            seat_no = self.total_seats - self.available_seats + 1
            
            self.bookings[booking_id] = {"name": name, "age": age, "seat_no": seat_no}
            self.available_seats -= 1
            
            print(f"\n✅ Booking Successful! Your ID is {booking_id}. Seat No: {seat_no}")
        else:
            print("\n❌ Sorry, no seats available.")

    def view_ticket(self):
        try:
            bid = int(input("Enter Booking ID to view: "))
            if bid in self.bookings:
                ticket = self.bookings[bid]
                print(f"\n--- Ticket Details ---")
                print(f"ID: {bid} | Name: {ticket['name']} | Age: {ticket['age']} | Seat: {ticket['seat_no']}")
            else:
                print("\n❌ Invalid Booking ID.")
        except ValueError:
            print("Please enter a numeric ID.")

    def cancel_ticket(self):
        try:
            bid = int(input("Enter Booking ID to cancel: "))
            if bid in self.bookings:
                del self.bookings[bid]
                self.available_seats += 1
                print(f"\n✅ Ticket {bid} cancelled successfully.")
            else:
                print("\n❌ Booking ID not found.")
        except ValueError:
            print("Please enter a numeric ID.")

def main():
    system = RailwaySystem(50)
    while True:
        print("\n=== RAILWAY RESERVATION MENU ===")
        print("1. Check Availability\n2. Book Ticket\n3. View Ticket\n4. Cancel Ticket\n5. Exit")
        choice = input("Select an option (1-5): ")

        if choice == '1': system.check_availability()
        elif choice == '2': system.book_ticket()
        elif choice == '3': system.view_ticket()
        elif choice == '4': system.cancel_ticket()
        elif choice == '5': 
            print("Exiting system. Goodbye!")
            break
        else: print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
