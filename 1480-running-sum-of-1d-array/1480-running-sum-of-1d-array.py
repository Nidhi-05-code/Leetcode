class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        total_sum = 0
        result = []
        for num in nums:
            total_sum  +=num
            result.append(total_sum)
        return result