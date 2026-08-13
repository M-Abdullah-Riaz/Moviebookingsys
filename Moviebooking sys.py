print("===== CINEMA TICKET BOOKING SYSTEM =====")

again = "yes"

while again == "yes":
#available movies
    print("\nAvailable Movies")
    print("1. Avengers")
    print("2. Avatar")
    print("3. Spider-Man")
# Prompt user for movie selection
    movie = int(input("Enter movie number: "))
#movie selection using match-case
    match movie:
        case 1:
            movie_name = "Avengers"
            available = 50
        case 2:
            movie_name = "Avatar"
            available = 40
        case 3:
            movie_name = "Spider-Man"
            available = 35
        case _:
            movie_name = "Invalid"
            available = 0

    if movie_name != "Invalid":

        print("\nShow Times")
        print("1. 10:00 AM")
        print("2. 2:00 PM")
        print("3. 6:00 PM")

        show = int(input("Choose show time: "))

        match show:
            case 1:
                show_time = "10:00 AM"
            case 2:
                show_time = "2:00 PM"
            case 3:
                show_time = "6:00 PM"
            case _:
                show_time = "Invalid"
#age input and category selection
        age = int(input("Enter your age: "))
# age verification 
        if age < 13:
            category = "Child"
            price = 5
        elif age <= 18:
            category = "Student"
            price = 8
        elif age < 60:
            category = "Adult"
            price = 12
        else:
            category = "Senior Citizen"
            price = 7

        tickets = int(input("Enter number of tickets: "))
# Bill Count / print bill details
        if tickets <= available:
            total = tickets * price

            print("\n===== BOOKING DETAILS =====")
            print("Movie:", movie_name)
            print("Show Time:", show_time)
            print("Category:", category)
            print("Price per Ticket: £", price)
            print("Tickets:", tickets)
            print("Total Bill: £", total)
            print("Booking Confirmed!")
        else:
            print("Sorry! Only", available, "tickets are available.")

    else:
        print("Invalid movie selection!")
#again prompt
    again = input("\nDo you want to book another ticket? (yes/no): ").lower()
#thank you message
print("\nThank you for using the Cinema Ticket Booking System!")
