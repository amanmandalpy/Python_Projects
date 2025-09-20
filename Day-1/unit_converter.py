def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles/0.621371

if __name__ == '__main__':
    print("Unit Converter")
    print("1. Km to Miles")
    print("2. Miles to Km")


    choice = input("Choose option (1/2): ")

    if choice == "1":
        km = float(input("Enter kilometers: "))
        print(f"{km} km = {km_to_miles(km):.2f} miles")

    elif choice == "2":
        miles = flaot(input("Entre miles: "))
        print(f"{miles} miles = {miles_to_km(miles):.2f} km")

    else:
        print("Invalid choice")