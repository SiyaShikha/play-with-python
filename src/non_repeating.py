from collections import Counter

# def first_non_repeating(nums : list[int]) -> int | None:
#     """
#     returns first non repeating number from the list
#     """
#     for i, n in enumerate(nums):
#         if n in nums[i+1:] or n in nums[:i]:
#             continue
#         return n
#     return None

def first_non_repeating(nums : list[int]) -> int | None:
    """
    returns first non repeating number from the list
    """
    frequency = Counter(nums)
    for num in nums:
        if frequency[num] == 1:
            return num
    return None