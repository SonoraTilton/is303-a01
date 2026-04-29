"""
Sonora Tilton
IS 303-a01

Event Budget Calculator
This program calculates an estimated budget for campus events
based on the number of people attending.

Inputs:
- event name (str)
- fixed decor costs (float)
- number of attendees (int)
- variable cost per person (float)

Processes:
- number of attendees plus variable cost per person --> total variable cost
- total variable cost plus fixed decor costs --> total budget

Outputs:
- message to organizer approximating the total budget, including the fixed decor costs

"""

#inputs
event = input("What is your event? ")
fixed_decor = float(input("How much do you expect to spend on decor? "))
attendees = int(input("How many people do you expect to attend? "))
cost_per_person = float(input("How much will food and other variables costs be per attendee? "))

#processes
total_variable_cost = cost_per_person * attendees
final_budget = total_variable_cost + fixed_decor

#output
print(f"With {attendees} attendees at {event}, you have an anticipated budget of ${final_budget:.2f}")