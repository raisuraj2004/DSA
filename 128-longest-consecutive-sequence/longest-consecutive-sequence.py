class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set=set(nums)
        max_count=0

        for i in num_set:
            if i-1 not in num_set:
                count=1
                while i+ count in num_set:
                    count+=1
                max_count=max(max_count,count)
        return(max_count)
