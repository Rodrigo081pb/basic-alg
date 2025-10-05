def rotated_array_search(input_list, number):
	"""
	Find the index by searching in a rotated sorted array

	Args:
	   input_list(array), number(int): Input array to search and the target
	Returns:
	   int: Index or -1
	"""
	left, right = 0, len(input_list) - 1
	while left <= right:
		mid = (left + right) // 2
		if input_list[mid] == number:
			return mid
		# Verifica se a metade esquerda está ordenada
		if input_list[left] <= input_list[mid]:
			if input_list[left] <= number < input_list[mid]:
				right = mid - 1
			else:
				left = mid + 1
		else:
			# Metade direita está ordenada
			if input_list[mid] < number <= input_list[right]:
				left = mid + 1
			else:
				right = mid - 1
	return -1

def linear_search(input_list, number):
	for index, element in enumerate(input_list):
		if element == number:
			return index
	return -1
    
def test_function(test_case):
	input_list = test_case[0]
	number = test_case[1]
	result_linear = linear_search(input_list, number)
	result_rotated = rotated_array_search(input_list, number)
	if result_linear == result_rotated:
		print("Pass")
	else:
		print("Fail")

test_function([[6, 7, 8, 9, 10, 1, 2, 3, 4], 6])
test_function([[6, 7, 8, 9, 10, 1, 2, 3, 4], 1])
test_function([[6, 7, 8, 1, 2, 3, 4], 8])
test_function([[6, 7, 8, 1, 2, 3, 4], 1])
test_function([[6, 7, 8, 1, 2, 3, 4], 10])

"""
Problem 2: Search in a rotated sorted array
Algorithm: Modified Binary Search

Design:
- Uses binary search adapted for rotated sorted arrays.
- Returns -1 if not found or array is empty.
- Time Complexity: O(log n)
- Space Complexity: O(1)
"""
# Test cases (including edge cases)
test_function([[6, 7, 8, 9, 10, 1, 2, 3, 4], 6])
test_function([[6, 7, 8, 9, 10, 1, 2, 3, 4], 1])
test_function([[6, 7, 8, 1, 2, 3, 4], 8])
test_function([[6, 7, 8, 1, 2, 3, 4], 1])
test_function([[6, 7, 8, 1, 2, 3, 4], 10])
# Edge cases
test_function([[], 5])  # Empty array
test_function([[1], 1])  # Single element
test_function([[2**30, 1, 2, 3], 2**30])  # Very large number
