class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        N = len(nums)
        if N == 1:
            return 1
        i = 0
        j = i + 1

        while j < N:
            if nums[i] != nums[j]:
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
            j += 1

        return i + 1