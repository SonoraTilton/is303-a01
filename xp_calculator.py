"""
Sonora Tilton
IS 303 - A01

XP Calculator
This program calculates how many play sessions are
expected to be necessary to reach a desired amount of XP.

Inputs:
- username (str)
- current xp (int)
- target xp (int)
- xp earned per session (int)

Processes:
- target xp - current xp --> required xp
- rerquired xp divided by xp per session (using //)

Outputs:
- message to player of approximate sessions
needed to reach desired xp

"""

#inputs
username = input("What is your username? ")
current_xp = int(input("How much XP do you have now? "))
target_xp = int(input("What is your target amount of XP? "))
xp_per_session = int(input("How much xp do you typically earn per session? "))

#processes
req_xp = target_xp - current_xp
needed_sessions = req_xp // xp_per_session

#output
print(f"{username}, you need approximately {needed_sessions} play session to reach {target_xp}XP.")
