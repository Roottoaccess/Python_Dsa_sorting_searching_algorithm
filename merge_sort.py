# Writing the scirpt for merge sort algorithm.....

def merge_array(left, right):
    result = [] # Taking this list to store the result after doing the merging....
    i , j = 0 ,0
    # Finding the length
    n, m = len(left), len(right)
# Checking the conditions and proceding
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    if i < n:
        while i < n:
            result.append(left[i])
            i += 1
    if j < m:
        while j < m:
            result.append(right[j])
            j += 1
    return result
# This is the merge sort function which is a recursive....
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    return merge_array(left_half,right_half)

# Calling the merge sort function.....
arr = [3,1,2,4,1,5,2,6,4]
print(f'This is the unsorted array: {arr}')
print(f'This is the sorted array: {merge_sort(arr)}')