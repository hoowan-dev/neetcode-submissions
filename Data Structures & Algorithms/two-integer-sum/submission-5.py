class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0,1]

        map = { target - nums[0] : 0 } # compliment : index

        for i in range(1, len(nums)):
            num = nums[i]
            if num in map:
                return [ map[num], i ]

            map[target - num] = i

        # error state
        return [0,0]