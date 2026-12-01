"""
AoC 2026
Day 1 Part 2

Input:      txt file of integers, each row is a single number

Process:    Now, find the three ID numbers that appear the least often
            Multiply these three numbers together
        
Output:     Result of multiplying the three least common numbers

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
        
## Find least common number

## (1) Sort the dictionary
print(freq_table.items())
sorted_freq_table = list(sorted(freq_table.items(), key=lambda item: item[1]))

first_num,first_freq     = sorted_freq_table[0]
second_num,second_freq   = sorted_freq_table[1]
third_num,third_freq     = sorted_freq_table[2]

print("\n")
print(first_num, first_freq)
print(second_num, second_freq)
print(third_num, third_freq)    


answer = (int(first_num)*int(second_num)*int(third_num))

print(answer)