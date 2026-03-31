import json
import os
from datetime import datetime, timedelta

class Room:
    def __init__(self, room_id, room_type, price_per_night):
        self.room_id = room_id
        self.room_type = room_type  # Single, Double, Suite
        self.price_per_night = price_per_night
        self.is_available = True
        self.current_guest = None

    def to_dict(self):
        return {
            'room_id': self.room_id,
            'room_type': self.room_type,
            'price_per_night': self.price_per_night,
            'is_available': self.is_available,
            'current_guest': self.current_guest
        }


class Guest:
    def __init__(self, guest_id, name, email, phone):
        self.guest_id = guest_id
        self.name = name
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            'guest_id': self.guest_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone
        }


class Booking:
    def __init__(self, booking_id, guest, room, check_in_date, check_out_date):
        self.booking_id = booking_id
        self.guest = guest
        self.room = room
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.total_price = self.calculate_total_price()
        self.booking_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def calculate_total_price(self):
        check_in = datetime.strptime(self.check_in_date, "%Y-%m-%d")
        check_out = datetime.strptime(self.check_out_date, "%Y-%m-%d")
        nights = (check_out - check_in).days
        return nights * self.room.price_per_night

    def to_dict(self):
        return {
            'booking_id': self.booking_id,
            'guest_name': self.guest.name,
            'room_id': self.room.room_id,
            'check_in': self.check_in_date,
            'check_out': self.check_out_date,
            'total_price': self.total_price,
            'booking_date': self.booking_date
        }


class HotelManagementSystem:
    def __init__(self):
        self.rooms = {}
        self.guests = {}
        self.bookings = {}
        self.room_counter = 1
        self.guest_counter = 1
        self.booking_counter = 1
        self.initialize_rooms()

    def initialize_rooms(self):
        """Create sample rooms"""
        room_data = [
            ("Single", 50),
            ("Single", 50),
            ("Double", 80),
            ("Double", 80),
            ("Suite", 150),
        ]
        for room_type, price in room_data:
            room = Room(self.room_counter, room_type, price)
            self.rooms[self.room_counter] = room
            self.room_counter += 1

    def add_guest(self, name, email, phone):
        """Add a new guest"""
        guest = Guest(self.guest_counter, name, email, phone)
        self.guests[self.guest_counter] = guest
        self.guest_counter += 1
        print(f"✓ Guest '{name}' added successfully! (ID: {guest.guest_id})")
        return guest

    def view_available_rooms(self):
        """Display all available rooms"""
        available = [room for room in self.rooms.values() if room.is_available]
        if not available:
            print("❌ No rooms available!")
            return
        
        print("\n" + "="*60)
        print("AVAILABLE ROOMS")
        print("="*60)
        for room in available:
            print(f"Room ID: {room.room_id} | Type: {room.room_type} | Price: ${room.price_per_night}/night")
        print("="*60 + "\n")

    def view_all_rooms(self):
        """Display all rooms with status"""
        print("\n" + "="*60)
        print("ALL ROOMS")
        print("="*60)
        for room_id, room in sorted(self.rooms.items()):
            status = "BOOKED" if not room.is_available else "AVAILABLE"
            guest_info = f" (Guest: {room.current_guest})" if room.current_guest else ""
            print(f"Room {room_id} | {room.room_type} | ${room.price_per_night}/night | {status}{guest_info}")
        print("="*60 + "\n")

    def book_room(self, guest_id, room_id, check_in_date, check_out_date):
        """Book a room for a guest"""
        if guest_id not in self.guests:
            print("❌ Guest not found!")
            return
        
        if room_id not in self.rooms:
            print("❌ Room not found!")
            return
        
        room = self.rooms[room_id]
        if not room.is_available:
            print(f"❌ Room {room_id} is already booked!")
            return
        
        guest = self.guests[guest_id]
        booking = Booking(self.booking_counter, guest, room, check_in_date, check_out_date)
        
        self.bookings[self.booking_counter] = booking
        room.is_available = False
        room.current_guest = guest.name
        
        print(f"\n✓ Booking Confirmed!")
        print(f"  Booking ID: {booking.booking_id}")
        print(f"  Guest: {guest.name}")
        print(f"  Room: {room_id} ({room.room_type})")
        print(f"  Check-in: {check_in_date}")
        print(f"  Check-out: {check_out_date}")
        print(f"  Total Price: ${booking.total_price}\n")
        
        self.booking_counter += 1

    def cancel_booking(self, booking_id):
        """Cancel a booking"""
        if booking_id not in self.bookings:
            print("❌ Booking not found!")
            return
        
        booking = self.bookings[booking_id]
        room = booking.room
        room.is_available = True
        room.current_guest = None
        
        del self.bookings[booking_id]
        print(f"✓ Booking {booking_id} cancelled successfully!")

    def view_bookings(self):
        """Display all bookings"""
        if not self.bookings:
            print("❌ No bookings found!")
            return
        
        print("\n" + "="*80)
        print("ALL BOOKINGS")
        print("="*80)
        for booking_id, booking in sorted(self.bookings.items()):
            print(f"Booking ID: {booking_id}")
            print(f"  Guest: {booking.guest.name} ({booking.guest.email})")
            print(f"  Room: {booking.room.room_id} ({booking.room.room_type})")
            print(f"  Check-in: {booking.check_in_date} | Check-out: {booking.check_out_date}")
            print(f"  Total: ${booking.total_price}")
            print("-"*80)
        print("="*80 + "\n")

    def view_guest_bookings(self, guest_id):
        """View bookings for a specific guest"""
        if guest_id not in self.guests:
            print("❌ Guest not found!")
            return
        
        guest_bookings = [b for b in self.bookings.values() if b.guest.guest_id == guest_id]
        
        if not guest_bookings:
            print(f"❌ No bookings found for guest {guest_id}!")
            return
        
        print(f"\n✓ Bookings for {self.guests[guest_id].name}:")
        for booking in guest_bookings:
            print(f"  Booking ID: {booking.booking_id}")
            print(f"    Room: {booking.room.room_id} ({booking.room.room_type})")
            print(f"    Check-in: {booking.check_in_date} | Check-out: {booking.check_out_date}")
            print(f"    Total: ${booking.total_price}\n")


def main():
    """Main menu"""
    hotel = HotelManagementSystem()
    
    while True:
        print("\n" + "="*50)
        print("🏨 HOTEL MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add Guest")
        print("2. View Available Rooms")
        print("3. View All Rooms")
        print("4. Book Room")
        print("5. View All Bookings")
        print("6. View Guest Bookings")
        print("7. Cancel Booking")
        print("8. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == "1":
            name = input("Enter guest name: ").strip()
            email = input("Enter email: ").strip()
            phone = input("Enter phone: ").strip()
            hotel.add_guest(name, email, phone)
        
        elif choice == "2":
            hotel.view_available_rooms()
        
        elif choice == "3":
            hotel.view_all_rooms()
        
        elif choice == "4":
            try:
                guest_id = int(input("Enter guest ID: "))
                room_id = int(input("Enter room ID: "))
                check_in = input("Enter check-in date (YYYY-MM-DD): ")
                check_out = input("Enter check-out date (YYYY-MM-DD): ")
                hotel.book_room(guest_id, room_id, check_in, check_out)
            except ValueError:
                print("❌ Invalid input!")
        
        elif choice == "5":
            hotel.view_bookings()
        
        elif choice == "6":
            try:
                guest_id = int(input("Enter guest ID: "))
                hotel.view_guest_bookings(guest_id)
            except ValueError:
                print("❌ Invalid input!")
        
        elif choice == "7":
            try:
                booking_id = int(input("Enter booking ID to cancel: "))
                hotel.cancel_booking(booking_id)
            except ValueError:
                print("❌ Invalid input!")
        
        elif choice == "8":
            print("\n👋 Thank you for using Hotel Management System!")
            break
        
        else:
            print("❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
