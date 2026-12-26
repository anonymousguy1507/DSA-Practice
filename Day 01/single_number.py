# https://dsa.apnacollege.in/single-number
# Problem Statement
# Given a non-empty array of integers nums[] where every element appears exactly twice except one element that appears only once,
# find that single element.

# Examples
# Input: nums = [7, 3, 5, 3, 7]
# Output: 5
# Explanation: All the numbers appear twice except 4, so 4 is the single number.

# Input: nums = [4, 1, 2, 1, 2]
# Output: 4
# Explanation: All the numbers appear twice except 5, so 5 is the single number.

#Function Definition
# def singleNumber(arr):
#     n = len(arr)
#     for i in range(n):
#         count = 0
#         for j in range(n):
#             if arr[i] == arr[j]:
#                 count += 1
        
#         if count == 1:
#             return arr[i]
    
#     return -1
from collections import Counter

def singleNumber(arr):
    n = len(arr)
    hashMap = dict(Counter(arr))

    for key, value in hashMap.items():
        if value == 1:
            return key

# Driver Code
arr = list(map(int, input().split()))

result = singleNumber(arr)
print(result)