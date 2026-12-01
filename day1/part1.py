"""
AoC 2026
Day 1 Part 1

Input:      txt file of integers, each row is a single number

Process:    Find the three IDs that appear the most often
            Multiply these three items together
        
Output:     Result of multiplying the three most common numbers

"""

## Create a frequency table
freq_table = {}
with open("day1/data/input1.txt", "r") as infile:
    for num in infile:
        num = (num.strip()).replace("\n","")
        if str(num) in freq_table:
            freq_table[str(num)] = (freq_table[str(num)] + 1)
        else:
            freq_table[str(num)] = 1
        
## Find most common number
first       = 0
first_freq  = 0
second      = 0
second_freq = 0
third       = 0
third_freq  = 0

for number,freq in freq_table.items():
    if freq > first_freq:
        first_freq = freq
        first = number
    elif freq <= first_freq and freq > second_freq:
        second_freq = freq
        second = number
    elif freq <= second_freq and freq > third_freq:
        third_freq = freq
        third = number
        
print(f"First:  {first:<6} @ {first_freq}")
print(f"Second: {second:<6} @ {second_freq}")
print(f"Third:  {third:<6} @ {third_freq}")

answer = (int(first) * int(second) * int(third))
print(f"Answer is {answer}")