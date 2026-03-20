# Justin Ford
# Flights
# BR04
# July 8, 2025

print("Welcome to the flight cost calculator!\n")

cost = float(input("What is the base flight cost?\n"))

adults = int(input("How many adults are going?\n"))

kids = int(input("How many children are going?\n"))

discount = cost*0.10

adult_cost = cost*adults

kids_cost = (cost-discount)*kids

total_cost = adult_cost + kids_cost

print("Receipt:\n")

print("%d Adults @ $%.2f\t\t$ %.2f\n" % (adults, cost, adult_cost))

print("%d Children @ $%.2f\t$ %.2f\n" % (kids, cost-discount, kids_cost))

print("Total\t\t\t$ %.2f" % (total_cost))
