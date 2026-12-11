# let's go next permutation / Narayana’s algorithm

class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:

        nums = sorted(nums)
        perms = [nums.copy()]
        n = len(nums)

        while True:
            # starting from the right find first the element smaller than its successor
            for k in range(n - 1, 0, -1):
                if nums[k - 1] < nums[k]:
                    break
            # already at the last permutation
            else:
                return perms

            # starting from the right find first element larger than pivot
            pivot_ix = k - 1
            for k in range(n - 1, 0, -1):
                if nums[k] > nums[pivot_ix]:
                    break

            # swap them
            nums[k], nums[pivot_ix] = nums[pivot_ix], nums[k]

            # reverse all elements to the right of pivot
            nums[pivot_ix + 1:] = reversed(nums[pivot_ix + 1:])

            perms.append(nums.copy())


nums = [2, 2, 1, 1]
s = Solution()
print(s.permuteUnique(nums))
