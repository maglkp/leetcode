from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        solutions = []
        self.permute_rec(solutions, nums, [], len(nums))
        return solutions

    def permute_rec(self, solutions, items, acc, k):
        if len(acc) == k:
            solutions.append(acc)
            return

        for i in range(len(items)):
            self.permute_rec(solutions, items[:i] + items[i + 1:], acc + [items[i]], k)


# nums = [1, 2, 3]
# s = Solution()
# print(s.permute(nums))


def permutations(nums):
    result = []

    def backtrack(start):
        if start == len(nums):
            result.append(nums.copy())
            return

        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]

            backtrack(start + 1)

            nums[start], nums[i] = nums[i], nums[start]  # undo swap

    backtrack(0)
    return result


print(permutations([1, 2, 3]))