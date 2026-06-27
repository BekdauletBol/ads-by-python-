# O(n) linear
# проходим каждый элементу один раз

def find_max(arr):
    max_val = arr[0]
    for x in arr:   # n iterations
        if x > max_val:
            max_val = x
    return max_val
