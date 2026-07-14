#trip_planner.py - Road trip budget planner
print("=== Road Trip Budget Planner ===") 

#Ask the traveler for information:
destination = input("\nEnter your Destination:")
distance = float(input("\nEnter the Distance to your destination (in miles): "))
mpg = float(input("Enter your car's fuel efficiency (in miles per gallon): "))
gas_price = float(input("Enter the current gas price (per gallon): "))
nights = int(input("Enter the number of nights you will stay: "))
hotel_cost = float(input("Enter the cost of your hotel per night: "))
food_budget = float(input("Enter your daily food budget: "))
 
#Calculations for gallons of gas needed, totatl gas cost, total hotel cost, total food cost:(nights +1) * food_budget (1 more day than nights), grand total:

gallons_needed = distance / mpg
total_gas_cost = gallons_needed * gas_price
total_hotel_cost = nights * hotel_cost
food_days = nights + 1
total_food_cost = food_days * food_budget
grand_total = total_gas_cost + total_hotel_cost + total_food_cost

#Display the results
print("\n=== Road Trip Budget Planner ===")
print(f"\nDestination: {destination}")
print(f"Distance: {distance:.2f} miles")

print("\n--- Cost Breakdown ---")

print(f"\nGas ({round(gallons_needed, 2)} gal @  ${gas_price:.2f}/gal):    ${total_gas_cost:.2f}")
print(f"\nHotel({nights} nights @ ${hotel_cost:.2f}):    ${total_hotel_cost:.2f}")
print(f"\nFood({food_days} days @ ${food_budget:.2f}):     ${total_food_cost:.2f}")
print("-" * 30)
print(f"\nEstimated Total:     ${grand_total:.2f}")