# question 2206
# l = [3,2,3,2,2,2]
# d = {}
# for i in l:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# for i in d.values():
#     if i %2 == 0:
#         print(f"pair{d}")
#     else:
#         print(f"not a pair{d}")

# question 2341
# nums = []
# d = {} 
# for i in nums:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
#     pairs = 0
#     leftover = 0
#     for i in d.values():
#         pairs = pairs + i // 2 #to calculate pairs we will use//
#         leftover = leftover + i % 2 # to calulate leftover we will use %
#     return [pairs,leftover]

# question 2357
# nums = [1,5,0,3,5]
# l = []
# for i in nums:
#     if i in l:
#         continue
#     elif i == 0 :
#         continue
#     else:
#         l.append(i)
# return(l)

# question 2293
# nums = [1,3,5,2,4,8,2,2]
# while len(nums) > 1:
#     newNums = []
#     for i in range(len(nums)//2):
#         if i % 2 == 0:
#             newNums.append(min(nums[2*i],nums[2*i+1]))
#         else:
#             newNums.append(max(nums[2*i],nums[2*i+1]))
#     nums = newNums 
# return nums

# while len(nums) > 1:
#             newNums = []
#             for i in range(len(nums)//2):
#                 if i % 2 == 0:
#                     newNums.append(min(nums[2*i],nums[2*i+1]))
#                 else:
#                     newNums.append(max(nums[2*i],nums[2*i+1]))
#             nums = newNums 
#         return nums[0]
