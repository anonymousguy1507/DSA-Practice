# https://dsa.apnacollege.in/merge-2-sorted-arrays
#Given two integer arrays nums1 and nums2 , sorted in non-decreasing order, and two integers m and n, 
#representing the number of elements in nums1 and nums2 , respectively.
#Task: Merge nums2 into nums1 so that nums1 becomes a single sorted array in non-decreasing order.


# Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
# Output: [1,2,2,3,5,6]
# Explanation: The arrays we are merging are [1, 2, 3] and [2, 5, 6].
# The result of the merge is [1,2,2,3,5,6], with the underlined elements coming from nums1.

# Input: nums1 = [1], m = 1, nums2 = [], n = 0
# Output: [1]
# Explanation: The arrays we are merging are [1] and [].
# The result of the merge is [1].

# Input: nums1 = [0], m = 0, nums2 = [1], n = 1
# Output: [1]
# Explanation: The arrays we are merging are [] and [1].
# The result of the merge is [1].

def mergeTwoSortedArray(nums1, m , nums2, n):
    idx = m + n -1
    i = m - 1
    j = n - 1

    while i >= 0 and j >=0 :
        if nums1[i] > nums2[j]:
            nums1[idx] = nums1[i]
            i -= 1
        else:
            nums1[idx] = nums2[j]
            j -= 1
        
        idx -= 1
    
    while j >= 0:
        nums1[idx] = nums2[j]
        idx -= 1
        j -= 1
    print(nums1)

# Driver Code
m = int(input())
nums1 = list(map(int, input().split()))

n = int(input())
nums2 = list(map(int, input().split()))

mergeTwoSortedArray(nums1, m , nums2, n)
print(nums1)

