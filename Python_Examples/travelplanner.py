# Justin Ford
# Travel Destinations
# BR04
# July 22, 2025


def display_menu():
    print("1. Add destination")
    print("2. Remove destination")
    print("3. Find destinations")
    print("4. View all destinations")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    return choice

def add_destination(travel_list):
    print("\n")
    add = input("Enter destination name: ")
    travel_list.append(add)
    print("%s has been added to your wishlist!" % (add))
    return travel_list

def remove_destination(travel_list):
    for i in range(len(travel_list)):
        print("%d. %s (%d)" % (i+1, travel_list[i], i))
    delete = int(input("Which destination will you remove? "))
    if delete in range(len(travel_list)):
        print("%s deleted" % (travel_list[delete]))
        travel_list.pop(delete)   
    else:
        print("Not a valid option")
    return travel_list
        

def find_destinations(travel_list):
    search = input("Enter a letter or pattern to search for: ")
    print("Destinations containing \"%s\"" % (search))
    for i in range(len(travel_list)):
        if search in travel_list[i]:
            print("- %s" % travel_list[i])
    
def view_destinations(travel_list):
    print("\n")
    if (len(travel_list) == 0):
        print("No destinations have been entered")
    else:
        print("Your Travel Wishlist:")
        for i in range(len(travel_list)):
            print("%d. %s" % (i+1, travel_list[i]))
      
def main():
    print("Welcome to the Travel Wishlist Manager!\n")
    travel_list = []
    menu = display_menu()
    while(menu != 5):
        if(menu == 1):
            add_destination(travel_list)
            print("\n")
        elif(menu == 2):
            remove_destination(travel_list)
            print("\n")
        elif(menu == 3):
            find_destinations(travel_list)
            print("\n")
        elif(menu == 4):
            view_destinations(travel_list)
            print("\n")
        else:
            print("Invalid Choice")
            
        menu = display_menu()
            
    print("Goodbye")
    
main()
