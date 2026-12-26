def binary_search(numbers, item):
    
    low = 0
    high = len(numbers) - 1
    
    while low <= high:
        
        mid = (low + high) // 2      # 0+9 // 2 = 4     //-- ye 0.23 ko ignor krta he 
        guess = numbers[mid]
        
        if guess == item:
            return mid
        if guess > item:
            high = mid - 1       #etle have te 4 krta nano etle 3 thy jase mid
        else:
            low = mid + 1
    return None

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(binary_search(my_list, 7))
print(binary_search(my_list, -1))

print(len(my_list))
print(len(my_list)-1)