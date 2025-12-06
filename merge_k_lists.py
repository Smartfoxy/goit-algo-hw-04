def merge_k_lists_option_1(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    if len(lists) == 1:
        return lists[0]
    
    merged_part = merge_two_lists(lists[0], lists[1])
    lists[:2] = [merged_part]
    return merge_k_lists_option_1(lists)


def merge_two_lists(left: list[int], right: list[int]) -> list[int]:
    merged = []
    while len(left) or len(right):
        if len(left) and len(right):
            if left[0] < right[0]:
                take = left.pop(0)
            else:
                take = right.pop(0)
            merged.append(take)
        elif len(left):
            merged.extend(left)
            left = []
        else:
            merged.extend(right)
            right = []

    return(merged)


def merge_k_lists_option_2(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    if len(lists) == 1:
        return lists[0]
    
    merged = []
    while any(lists):
        min_val = None
        min_i = None
        for i, lst in enumerate(lists):
            if not lst:
                continue
            if min_val == None or  lst[0] < min_val:
                min_val = lst[0]
                min_i = i
            
            take = lists[min_i].pop[0]
            merged.append(take)
          


list1 = [[1,7], [1,3,4,10,30,45], [13,15,28,63], [], [1,5,205]]
list2 = [[1,7]]
list3 = []
print(merge_k_lists_option_1(list1))
print(merge_k_lists_option_1(list2))
print( merge_k_lists_option_1(list3))

print('-' * 60)

print( merge_k_lists_option_2(list1))
print( merge_k_lists_option_2(list2))
print( merge_k_lists_option_2(list3))