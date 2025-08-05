# This is the script for binary searching.....
# This is the array / list which is going to pass in the function
arr = [2,5,6,1,8,14,66]
target = 8 # This is the target variable....
# creating the function of the binary searching and implementing it
def binary_search(arr, target):
    n = len(arr)
    low = 0; high = n - 1
    while low <= high: # First condition to enter the loop
        mid = (low + high) // 2
        if target == arr[mid]: # mid condition
            return mid
        elif target < arr[mid]: # 2nd Condition
            high = mid - 1
        else:
            low = mid + 1
    return -1 # If not found the  this will execute.....
print(binary_search(arr, target))# Calling the function....