# Scripting the insertion sorting algorithm....

arr = [3,5,6,4,8,9,10,7,1] # This is the actual array / list
print(f'At begining this is the unsorted array: {arr}')
n = len(arr) # Taking the length of the array
for i in range(1, n):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
# Displaying the array after applied the algorithm
print(f'This is the sorted array: {arr}')