import heapq

# different cables are given
cables= [4, 2, 8, 5, 9, 10, 3, 1]

# heapifying list with cables
heapq.heapify(cables)

# function to calculate merging cables minimizing cumulative length
def merge_cables(cables):
    sum_length=0 # total length of cables merged
    merges=[]    # saving steps of merging cables 

    while len(cables)>0:
        merge = heapq.heappop(cables) + heapq.heappop(cables)  # take 2 min cables from heap
        sum_length+=merge
        merges.append(sum_length)
    
    return sum_length, merges

# testing function
print(f"Cables given (heapified): {cables}")
args = merge_cables(cables)
print(f"Total length of cables is: {args[0]}")
print(f"Merging cables cumulative steps are: {args[1]}")
print(f"Cumulative total length of merging cables is: {sum(args[1])}")








