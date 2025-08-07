'''
I should get a list full of numbers in a random order and I should return a list
containing the numbers in order
'''
import copy
def sort_array(array_to_sort):
    index_to_swap = 0
    smallest_number = {'number':999, 'index':999}
    sorted_array = copy.deepcopy(array_to_sort)
    while index_to_swap < len(sorted_array):
        smallest_number['number'] = 999
        for number_index in range(index_to_swap, len(sorted_array)):
            if sorted_array[number_index] < smallest_number['number']:
                smallest_number['number'] = sorted_array[number_index]
                smallest_number['index'] = number_index
        print('1')

        sorted_array[smallest_number['index']] = sorted_array[index_to_swap]
        sorted_array[index_to_swap] = smallest_number['number']
        index_to_swap += 1

sort_array([5,1,3])

# Analysis
# for array of length n how many lines of code are run?
# We can deduce that for array of length n, the algorithm will run
# 8n^2 + 3 lines of code
# f(n) = 8n^2 + 3

# O(n^2)

# algorithm grows at a exponential rate