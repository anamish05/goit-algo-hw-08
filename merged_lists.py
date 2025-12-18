import heapq

# merging sorted lists into one sorted list using min heap
def merged_k_lists(lists):
    merged_list=[]  # initializing final list
    min_heap= []    # using min heap as temporary storage for elements from lists
    for list in lists:
        while list:
            el=heapq.heappop(list)   # adding min elements from each list to a min heap
            heapq.heappush(min_heap, el)
    while min_heap:                  # adding min elements from a min heap to a final list
        merged_list.append(heapq.heappop(min_heap))

    return merged_list


# testing function
lists = [[1, 4, 5], [1, 3, 4, 9], [2, 6], [0, 7, 15, 22]]
print(f"Given list of sorted lists: {lists}")
print(f"Sorted merged list: {merged_k_lists(lists)}")