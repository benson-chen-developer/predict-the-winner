class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        memo = {}

        def get_max_diff(i, j):
            #base: only one item is remaining
            if i == j:
                return nums[i]

            if (i, j) in memo:
                return memo[(i, j)]

            #choices, reccurrence relation
            pick_left = nums[i] - get_max_diff(i + 1, j)
            pick_right = nums[j] - get_max_diff(i, j - 1)

            memo[(i, j)] = max(pick_left, pick_right)

            return memo[(i, j)]

        return get_max_diff(0, len(nums) - 1) >= 0
