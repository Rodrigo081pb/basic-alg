"""
Problem 6: Find minimum and maximum in a list
Algorithm: Linear scan

Design:
- Scans the list once to find min and max values.
- Returns None for empty list.
- Time Complexity: O(n)
- Space Complexity: O(1)
"""
def get_min_max(ints):
	"""
	Return a tuple(min, max) out of list of unsorted integers.
	Args:
	   ints(list): list of integers containing one or more integers
	"""
	if not ints:
		return None
	min_val = max_val = ints[0]
	for num in ints[1:]:
		if num < min_val:
			min_val = num
		elif num > max_val:
			max_val = num
	return (min_val, max_val)

### Example Test Case of Ten Integers
import random
	
# Test cases (including edge cases)
l = [i for i in range(0, 10)]  # a list containing 0 - 9
random.shuffle(l)
print("Pass" if ((0, 9) == get_min_max(l)) else "Fail")
# Edge cases
print("Pass" if (None == get_min_max([])) else "Fail")  # Empty list
print("Pass" if ((5, 5) == get_min_max([5])) else "Fail")  # Single element
print("Pass" if ((-1000000, 1000000) == get_min_max([-1000000, 1000000])) else "Fail")  # Very large/small values

l = [i for i in range(0, 10)]  # a list containing 0 - 9
random.shuffle(l)

print("Pass" if ((0, 9) == get_min_max(l)) else "Fail")
