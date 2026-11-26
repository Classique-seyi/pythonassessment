def stats(nums):
    if not nums:
        return None
    smallest = nums[0]
    largest = nums[0]
    total = 0
    average = 0
    
    for num in nums:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num

        total += num
    average = total/ len(nums)
    return(smallest, largest, round(average, 2))
  


print(stats([4, 9, 2, 7]))
print(stats([5]))
print(stats([-3, -1, -2])) 
print(stats([])) 