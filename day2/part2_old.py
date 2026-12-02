"""
AoC 2026
Day 2 Part 1

Input:      txt file, the program on one single row of the file

Process:    Starting at red, count how far the program causes the robot to travel
            Depending on an inputted program, the program will jump to different waypoints
            The program tells the robot WHERE to go, and the waypoint path is a repeating roygbv pattern
        
Output:     Result of multiplying the three most common numbers

"""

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
# program = "rvvvbg"
        
## (2) Reorganise program
reorganised_program = ""
possible_letters = ["v","b","g","y","o","r"]
## If there is an r in the file, put one as first index because forces initial 6 step move
if program.find('r') != -1:
    program = program[:program.find('r')] + program[(program.find('r'))+1:]
    reorganised_program += "r"
for poss_letter in possible_letters:
    for prog_letter in program:
        if prog_letter == poss_letter:
            reorganised_program += prog_letter

print(reorganised_program)

## (3) Run Program against waypoint path
result = calc_distance_from_program(reorganised_program)

## (4) Display Result
print(f"Result from program computations: {result}")