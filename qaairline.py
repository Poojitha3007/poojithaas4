from devairline import (
    search_flight,
    get_seat_availability,
    calculate_fare,
    calculate_baggage_charge,
    book_ticket,
    cancel_booking
)

passed = 0
failed = 0


def test_case(name, actual, expected):

    global passed
    global failed

    if actual == expected:
        print(name + " : PASSED")
        passed += 1
    else:
        print(name + " : FAILED")
        print("Expected:", expected)
        print("Actual:", actual)
        failed += 1


print("======================================")
print("      AIRLINE RESERVATION QA TEST")
print("======================================")


result = search_flight("Chennai", "Delhi")

test_case(
    "1. Flight Search",
    "AI101" in result,
    True
)


result = get_seat_availability("AI101")

test_case(
    "2. Seat Availability",
    result,
    5
)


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

test_case(
    "3. Successful Booking",
    result["status"],
    "SUCCESS"
)


result = get_seat_availability("AI101")

test_case(
    "4. Seat Reduced After Booking",
    result,
    4
)


result = calculate_baggage_charge(15)

test_case(
    "5. Free Baggage Limit",
    result,
    0
)


result = calculate_baggage_charge(20)

test_case(
    "6. Excess Baggage",
    result,
    2500
)


result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Adult",
    "Economy"
)

test_case(
    "7. Economy Fare",
    result,
    5500
)


result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Adult",
    "Business"
)

test_case(
    "8. Business Class Fare",
    result,
    10500
)


result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Adult",
    "First"
)

test_case(
    "9. First Class Fare",
    result,
    18500
)


result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Child",
    "Economy"
)

test_case(
    "10. Child Passenger Discount",
    result,
    4500
)


result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Senior",
    "Economy"
)

test_case(
    "11. Senior Passenger Discount",
    result,
    4750
)


result = book_ticket(
    "B002",
    "Anil",
    "Adult",
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Economy",
    10
)
test_case(
    "12. Second Booking",
    result["status"],
    "SUCCESS"
)
result = book_ticket(
    "B003",
    "Kumar",
    "Adult",
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Economy",
    10
)
test_case(
    "13. Third Booking",
    result["status"],
    "SUCCESS"
)
result = get_seat_availability("AI101")
test_case(
    "14. Dynamic Pricing Seat Check",
    result,
    2
)
result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Adult",
    "Economy"
)
test_case(
    "15. Dynamic Fare After Seats Reduce",
    result,
    6750
)
result = book_ticket(
    "B004",
    "Suresh",
    "Adult",
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Economy",
    15
)
test_case(
    "16. Fourth Booking",
    result["status"],
    "SUCCESS"
)
result = get_seat_availability("AI101")
test_case(
    "17. One Seat Remaining",
    result,
    1
)
result = calculate_fare(
    "AI101",
    "2026-12-20",
    "2026-08-20",
    "Adult",
    "Economy"
)
test_case(
    "18. High Demand Dynamic Fare",
    result,
    8000
)
result = cancel_booking("B002")
test_case(
    "19. Booking Cancellation",
    result["status"],
    "CANCELLED"
)
test_case(
    "20. Refund Calculation",
    result["refund"],
    4400.0
)
print()
print("======================================")
print("              QA SUMMARY")
print("======================================")
print("Total Tests:", passed + failed)
print("Passed:", passed)
print("Failed:", failed)
if failed == 0:
    print("ALL QA TESTS PASSED")
else:
    print("QA TESTS FAILED")
    exit(1)