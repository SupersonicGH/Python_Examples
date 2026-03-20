# Justin Ford
# Airport Database
# BR04
# July 24, 2025

# Prints the main menu and returns the result to the main function
def main_menu():
    print("What would you like to do?")
    print("1. Add airport")
    print("2. Remove airport")
    print("3. Access")
    print("4. List Airports")
    print("5. Exit")
    choice = int(input(""))
    return choice
# Creates the dictionary and acts based on the input from main_menu
def main():
    print("Welcome to OIA!")
    airports = {}
    menu = main_menu()
    while(menu != 5):
        # Takes parameters and adds inputs to dictionary
        if(menu == 1):
           code = input("What is the airport's code?\n")
           name = input("What is the airport's name\n")
           distance = int(input("What is the distance from Orlando?\n"))
           airports[code] = name, distance
           print("Added")
        # Takes parameters and removes input from dictionary
        elif(menu == 2):
            remove = input("What airport would you like to remove?\n")
            if remove in airports:
                airports.pop(remove)
                print("Removed")
            else:
                print("Airport does not exist.")
        # Takes parameters and prints dictionary key's information
        elif(menu == 3):
            access = input("What is the airport code you would like to access?\n")
            if access in airports:
                print("%s - %d miles" % (airports[access][0], airports[access][1]))
            else:
                print("Airport does not exist.")
        # Prints out keys and airport names in dictionary
        elif(menu == 4):
            if (len(airports) == 0):
                print("No Airports")
            else:
                for key in airports:
                    print("%s - %s" % (key, airports[key][0]))
        # For anything that is not 1-5
        else:
            print("Invalid Choice")
        # Keeps the menu looping    
        menu = main_menu()

    print("Goodbye")
    
main()
