from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()            # stores indexes; their values are decreasing

        for i, x in enumerate(nums):
            # rule 1: remove smaller values from the back
            while q and nums[q[-1]] < x:
                q.pop()
            q.append(i)

            # rule 2: remove the front if it has left the window
            if q[0] <= i - k:
                q.popleft()

            # once the first full window exists, record its max
            if i >= k - 1:
                output.append(nums[q[0]])

        return output