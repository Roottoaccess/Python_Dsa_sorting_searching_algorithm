# Writing the code for selection sorting....
num = [6,3,2,4,9,1,5] # This is the unsorted array / list
print(f'List before sorting: {num}')
"""
Here we are selecting the min index and swap it with i
j -> started from i + 1
"""
def selection_sort(num): # Creating the selection sorting algorithm and applying the logic init....
    n = len(num)
    for i in range(0, n):
        min_index = i
        for j in range(i + 1, n):
            if num[j] < num[min_index]:
                min_index = j
        num[i], num[min_index] = num[min_index], num[i]
    return num # Returning the result
# Printing the result after sorting....
print(f'List after sorting: {selection_sort(num)}')
