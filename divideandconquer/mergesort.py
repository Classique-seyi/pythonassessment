def merge(left, right):
    num_list = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            num_list.append(left[i])
            i += 1
        else:
            num_list.append(right[j])
            j += 1
    num_list.extend(left[i:])
    num_list.extend(right[j:])
    return num_list

def merge_sort(num_list):
    if len(num_list) <= 1:
        return num_list

    mid = len(num_list) // 2

    left = num_list[:mid]
    right = num_list[mid:]

    return merge(left, right)


print(merge_sort([3, 7, 9,1,4,5,6]))