class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:                    # left half is sorted
                if nums[left] <= target < nums[mid]:       # target is in it
                    right = mid - 1
                else:
                    left = mid + 1
            else:                                          # right half is sorted
                if nums[mid] < target <= nums[right]:      # target is in it
                    left = mid + 1
                else:
                    right = mid - 1

        return -1