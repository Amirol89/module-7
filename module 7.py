# seasons = ("winter", "spring", "summer", "autumn")
#
# month = int(input("Enter the number of a month (1-12): "))
#
# season_index = (month % 12) // 3
#
# print("Season:", seasons[season_index])
#
#
# #
# # Create an empty set for storing names
# names = set()
#
# while True:
#     name = input("Enter a name (empty to stop): ")
#
#     if name == "":
#         break
#
#     if name in names:
#         print("Existing name")
#     else:
#         print("New name")
#         names.add(name)
#
# # Print all names
# print("\nNames entered:")
# for name in names:
#     print(name)

# Dictionary for storing airports
airports = {}

while True:
    print("\nChoose an option:")
    print("1 - Enter a new airport")
    print("2 - Fetch airport information")
    print("3 - Quit")

    choice = input("Your choice: ")

    if choice == "1":
        icao = input("Enter ICAO code: ").upper()
        name = input("Enter airport name: ")
        airports[icao] = name
        print("Airport added.")

    elif choice == "2":
        icao = input("Enter ICAO code: ").upper()
        if icao in airports:
            print("Airport name:", airports[icao])
        else:
            print("Airport not found.")

    elif choice == "3":
        print("Program ended.")
        break

    else:
        print("Invalid choice, try again.")


