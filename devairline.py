flights = {
    "AI101": {
        "source": "Chennai",
        "destination": "Delhi",
        "total_seats": 5,
        "available_seats": 5
    },
    "AI202": {
        "source": "Mumbai",
        "destination": "Bangalore",
        "total_seats": 5,
        "available_seats": 5
    }
}

class_fares = {
    "Economy": 5000,
    "Business": 10000,
    "First": 18000
}

passenger_discounts = {
    "Adult": 0,
    "Child": 0.20,
    "Senior": 0.15
}

bookings = {}


def search_flight(source, destination):

    results = []

    for flight_id, flight in flights.items():

        if flight["source"] == source and flight["destination"] == destination:
            results.append(flight_id)

    return results


def calculate_fare(
    flight_id,
    travel_date,
    booking_date,
    passenger_type,
    travel_class
):

    if flight_id not in flights:
        return None

    if travel_class not in class_fares:
        return None

    if passenger_type not in passenger_discounts:
        return None

    flight = flights[flight_id]

    base_fare = class_fares[travel_class]

    available = flight["available_seats"]
    total = flight["total_seats"]

    seats_filled = total - available

    if available == 0:
        return None

    if available <= 1:
        dynamic_multiplier = 1.50
    elif available <= 2:
        dynamic_multiplier = 1.25
    elif available <= 3:
        dynamic_multiplier = 1.10
    else:
        dynamic_multiplier = 1.00

    fare = base_fare * dynamic_multiplier

    discount = passenger_discounts[passenger_type]

    fare = fare * (1 - discount)

    if booking_date < travel_date:
        fare += 500

    return round(fare, 2)


def calculate_baggage_charge(baggage_kg):

    if baggage_kg < 0:
        return None

    free_limit = 15

    if baggage_kg <= free_limit:
        return 0

    extra = baggage_kg - free_limit

    return extra * 500


def book_ticket(
    booking_id,
    passenger_name,
    passenger_type,
    flight_id,
    travel_date,
    booking_date,
    travel_class,
    baggage_kg
):

    if passenger_name == "":
        return {
            "status": "FAILED",
            "reason": "Invalid passenger"
        }

    if passenger_type not in passenger_discounts:
        return {
            "status": "FAILED",
            "reason": "Invalid passenger type"
        }

    if flight_id not in flights:
        return {
            "status": "FAILED",
            "reason": "Invalid flight"
        }

    if travel_class not in class_fares:
        return {
            "status": "FAILED",
            "reason": "Invalid class"
        }

    if booking_id in bookings:
        return {
            "status": "FAILED",
            "reason": "Double booking"
        }

    if flights[flight_id]["available_seats"] <= 0:
        return {
            "status": "FAILED",
            "reason": "Flight fully booked"
        }

    baggage_charge = calculate_baggage_charge(baggage_kg)

    if baggage_charge is None:
        return {
            "status": "FAILED",
            "reason": "Invalid baggage"
        }

    fare = calculate_fare(
        flight_id,
        travel_date,
        booking_date,
        passenger_type,
        travel_class
    )

    if fare is None:
        return {
            "status": "FAILED",
            "reason": "Unable to calculate fare"
        }
    total_amount = fare + baggage_charge
    bookings[booking_id] = {
        "booking_id": booking_id,
        "passenger_name": passenger_name,
        "passenger_type": passenger_type,
        "flight_id": flight_id,
        "travel_date": travel_date,
        "booking_date": booking_date,
        "travel_class": travel_class,
        "fare": fare,
        "baggage_charge": baggage_charge,
        "total_amount": total_amount,
        "status": "CONFIRMED"
    }
    flights[flight_id]["available_seats"] -= 1
    return {
        "status": "SUCCESS",
        "booking_id": booking_id,
        "passenger_name": passenger_name,
        "flight_id": flight_id,
        "travel_class": travel_class,
        "fare": fare,
        "baggage_charge": baggage_charge,
        "total_amount": total_amount
    }
def cancel_booking(booking_id):
    if booking_id not in bookings:
        return {
            "status": "FAILED",
            "reason": "Booking not found"
        }
    booking = bookings[booking_id]
    if booking["status"] == "CANCELLED":
        return {
            "status": "FAILED",
            "reason": "Already cancelled"
        }
    booking["status"] = "CANCELLED"
    flight_id = booking["flight_id"]
    flights[flight_id]["available_seats"] += 1
    refund = booking["fare"] * 0.80
    return {
        "status": "CANCELLED",
        "refund": round(refund, 2)
    }
def get_seat_availability(flight_id):
    if flight_id not in flights:
        return None
    return flights[flight_id]["available_seats"]
if __name__ == "__main__":
    print("======================================")
    print("      AIRLINE RESERVATION SYSTEM")
    print("======================================")
    print("Available Flights:")
    print(search_flight("Chennai", "Delhi"))

    print("Seats Available on AI101:",
          get_seat_availability("AI101"))
    result = book_ticket(
        "B001",
        "Ravi",
        "Adult",
        "AI101",
        "2026-12-20",
        "2026-08-20",
        "Economy",
        15
    )
    print("Booking Status:", result["status"])
    if result["status"] == "SUCCESS":
        print("Booking ID:", result["booking_id"])
        print("Passenger:", result["passenger_name"])
        print("Fare:", result["fare"])
        print("Baggage Charge:", result["baggage_charge"])
        print("Total Amount:", result["total_amount"])