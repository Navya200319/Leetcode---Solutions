class Solution:
    def twoSum(self, nums, target):
        hash_map={}
        for i in range(len(nums)):
            rem=target-nums[i]
            if rem in hash_map:
                return i,hash_map[rem]
            hash_map[nums[i]]=i