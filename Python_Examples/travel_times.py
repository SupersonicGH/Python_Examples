# Justin Ford
# Travel Times
# BR04
# July 10, 2025

print("Welcome to the travel planner.")

# Input for how many places to visit and how much time is vailable
places = int(input("How many places are we visiting today?\n"))

time = int(input("How long do we have to visit today?\n"))

#Sets the initial values to zero
travel_distance = 0
travel_length = 0

#Adds minutes to the overall time of the trip
for i in range(places):
    distance = int(input("How long does it take to travel to location #%d\n" % (i+1)))
    travel_distance += distance
    length = int(input("How long would you like to stay in location #%d\n" % (i+1)))
    travel_length += length

#Adds the times together to get the total
total_time = travel_distance + travel_length

#Compares the total to the established time and decides whether there is enough time for the trip
print("This trip would take %d minutes." % (total_time))
if (time > total_time):
    print("You are able to take this trip.")
else:
    print("You are not able to take this trip in time.")
        
