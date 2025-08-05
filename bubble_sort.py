# This is the bubble sort script.....
# Defining a list....
num = [6,3,2,4,9,1,5] # This is a unsorted list
print(f'This is the unsorted list: {num}')

# The bubble sort is the technique where there is a concept that all the max values will be in the right most part of the list
"""
{n - 2, -1, -1}; {0, i + 1} -> because the end value is excluded.....
"""
n = len(num) # Taking the length of the num in the n variable....

for i in range(n - 2, -1 , -1):
    for j in range(0, i + 1):
        if num[j] > num[j + 1]:
            # Swapping the value if this conditions are true within them....
            num[j],num[j + 1] = num[j + 1], num[j]

# After applying the algorithm checking the result
print(f'This is the sorted list: {num}')