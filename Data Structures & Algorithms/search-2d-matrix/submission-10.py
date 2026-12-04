class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix[0]), len(matrix)
        low, high = 0, (m * n) - 1

        while low <= high:
            mid = (low + high) // 2
            row = mid // m
            col = mid % m

            val = matrix[row][col]

            if val > target:
                high = mid - 1
            
            elif val < target:
                low = mid + 1

            else:
                return True 

        return False
