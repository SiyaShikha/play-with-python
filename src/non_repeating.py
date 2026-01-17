from collections import Counter
from collections import defaultdict

# def first_non_repeating(nums : list[int]) -> int | None:
#     """
#     returns first non repeating number from the list
#     """
#     for i, n in enumerate(nums):
#         if n in nums[i+1:] or n in nums[:i]:
#             continue
#         return n
#     return None




# def first_non_repeating(nums : list[int]) -> int | None:
#     """
#     returns first non repeating number from the list
#     returns None if no such element exists
#     """
#     frequency = Counter(nums)
#     for num in nums:
#         if frequency[num] == 1:
#             return num
#     return None


def first_non_repeating(nums: list[int]) -> int | None:
    frequency = defaultdict(int)
    for num in nums:
        frequency[num] += 1
    
    for num in nums:
        if frequency[num] == 1:
            return num
    return None