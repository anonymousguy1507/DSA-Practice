# Given an array arr[] of size n, containing elements from the range 1 to n, and each element appears at most twice, return an array of all the integers that appears twice.

# Note: You can return the elements in any order.

# Examples:

# Input: arr[] = [2, 3, 1, 2, 3]
# Output: [2, 3] 
# Explanation: 2 and 3 occur more than once in the given array.
# Input: arr[] = [3, 1, 2] 
# Output: []
# Explanation: There is no repeating element in the array, so the output is empty.
# Constraints:

# arr.size() ≤ 106
# 1 ≤ arr[i] ≤ arr.size()

#Function Definition
def findDuplicate(arr: list[int]) -> list[int]:
    hash_map = {}
    result = []
    for i in arr:
        hash_map[i] = hash_map.get(i, 0) + 1

    for key, value in hash_map.items():
        if value > 1:
            result.append(key)
    
    return result

# Driver Code
arr = [2, 3, 1, 2, 3]  # Static Array
# arr = list(map(int, input().split()))
ans = list(findDuplicate(arr))
print(ans)