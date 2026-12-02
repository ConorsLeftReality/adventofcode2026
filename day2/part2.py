"""
AoC 2026
Day 2 Part 2

Input:      txt file, the program on one single row of the file

Process:    Same as part 2 for counting distance
            Reorganise the program so it travels the furthest distance
        
Output:     Distance travelled

"""

## TODO LATER

def calc_distance_from_program(program_input):
    program_pointer = 0
    waypoint_path = "roygbv"             # The whole waypoint path, extended as needed
    waypoint_extension = "roygbv"   # Extension to add to the main waypoint path
    distance = 0                    # Also used for index

    ## Work through program, iterates for each program
    for command in program_input:
        # print(command)
        # print(distance)
        
        ## Check if waypoint_path needs to be extended to allow for any possible move
        if (distance+1)+6 > len(waypoint_path):
            waypoint_path = waypoint_path + waypoint_extension
        
        ## Check the current waypoint and program instruction (Moved at end of each loop)
        current_waypoint = waypoint_path[distance]
        current_program_instruction = command
        
        ## (a) If the instruction is the same as the waypoint we are on, move to next instance (6 steps)
        if current_waypoint == current_program_instruction:
            distance += 6
        ## (b) Else, iterate by 1 and compare until you found the waypoint
        else:
            while current_waypoint != current_program_instruction:
                distance += 1
                current_waypoint = waypoint_path[distance]
        
    return distance

## ========================================================

## (1) Load Program
program = ""
with open("day2/data/input.txt", "r") as infile:
    for num in infile:
        program = num.strip()
#program = "roygbvroygbvroygbv"
        
## (2) Reorganise program
reorganised_program = ""
possible_letters    = ["v","b","g","y","o","r"]

## Make the program a list
program_list = list(program)

## Start of reorganised program, if an r in program, put one as first index because forces initial 6 step move
if program_list.index('r') != -1:
    program_list.remove('r')
    reorganised_program += "r"

## Rest of reorganisation
for letter in possible_letters:
    for prog_command in program_list:
        ## (a) If letter still in program, add to reorganised program
        if prog_command == letter:
            reorganised_program += letter
            program_list.remove(letter)

## (3) Run Program against waypoint path
result = calc_distance_from_program(reorganised_program)

## (4) Display Result
print(f"Result from program computations: {result}")