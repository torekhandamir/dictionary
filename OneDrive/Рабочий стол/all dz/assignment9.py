# def missing_elements(my_list: list) -> list:    task 1
#     if not my_list:
#         return []

#     present = {num: True for num in my_list}
#     missing = []

#     for num in range(my_list[0], my_list[-1] + 1):
#         if num not in present:
#             missing.append(num)

#     return missing
# print(missing_elements([1, 2, 4, 6, 7, 9]))  # Output: [3, 5, 8] т9 помогал так что могут выходить вот так коменты

# task 2
# def count_occurrences(my_list: list) -> dict:
#     result = {}

#     for item in my_list:
#         if item in result:
#             result[item] += 1
#         else:
#             result[item] = 1

#     return result
# print(count_occurrences([4,5,6,4,2,3,4,5,2]))  # Output: {4: 3, 5: 2, 6: 1, 2: 2, 3: 1}

# task 4
# def common_elements (list1: list, list2: list) -> list:
#     set1 = set(list1)
#     set2 = set(list2)

#     common = set1.intersection(set2)

#     return list(common)
# print(common_elements([1,2,3,4,5], [4,5,6,7,8]))  # Output: [4, 5]

# task 5
# def char_frequency(my_string: str) -> dict:
#     frequency = {}

#     for char in my_string:
#         if char in frequency:
#             frequency[char] += 1
#         else:
#             frequency[char] = 1

#     return frequency
# print(char_frequency("hello world"))  

# task 6
# def unique_elements(my_string: str) -> int:
#     words = my_string.split()
#     frequency = {}

#     for word in words:
#         if word in frequency:
#             frequency[word] += 1
#         else:
#             frequency[word] = 1

#     return len(frequency)
# print(unique_elements("hello world hello damir"))  # Output: 2
#  task 7
# def word_frequency(my_string:str) ->dict:
#     words = my_string.split()
#     frequency = {}

#     for word in words:
#         if word in frequency:
#             frequency[word] += 1
#         else:
#             frequency[word] = 1

#     return frequency
# print(word_frequency("hello world hello damir"))  # Output: {'hello': 2, 'world': 1, 'damir': 1}

# task 8
# def count_in_range(my_list: list, start: int, end: int) -> int:
#     unique_in_range = {x for x in my_list if start <= x <= end}
#     return len(unique_in_range)
# print(count_in_range([1, 2, 3, 4, 5, 4, 3, 2, 1], 2, 4))  # Output: 3

# task 9
# def swap_dict(d: dict) -> dict:
#     swapped = {}
#     for key, value in d.items():
#         if value not in swapped:
#             swapped[value] = key
#     return swapped
# print(swap_dict({1: 'a', 2: 'b', 3: 'c'}))  # Output: {'a': 1, 'b': 2, 'c': 3}

# task 10
# def is_subset(set1: set, set2: set) -> bool:
#     return set2.issubset(set1)
# print(is_subset({1, 2, 3, 4, 5}, {2, 3}))  # Output: True

# task 11
# def list_intersection(list1: list, list2: list) -> list:
#     return list(set(list1) & set(list2))

# print(list_intersection([1, 2, 3, 4, 5], [3, 4, 5, 6, 7]))

# task 12
# def list_union(list1: list, list2: list) -> list:
#     return list(set(list1) | set(list2))

# print(list_union([1, 2, 3, 4, 5], [3, 4, 5, 6, 7]))

# task 13
# def most_frequent(my_list: list) -> int:
#     return max(set(my_list), key=my_list.count)

# print(most_frequent([1, 2, 3, 1, 2, 4, 5, 4, 1]))


def least_frequent(my_list: list) -> int:
    return min(set(my_list), key=my_list.count)

print(least_frequent([1, 2, 3, 1, 2, 4, 5, 4, 1]))

