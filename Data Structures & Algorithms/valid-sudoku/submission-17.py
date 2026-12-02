class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            seen = set()
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue
                
                elif val in seen:
                    return False 
                
                else:
                    seen.add(val)
            

            for c in range(9):
                seen = set()
                for r in range(9):
                    val = board[r][c]
                    if val == '.':
                        continue
                    
                    elif val in seen:
                        return False
                    
                    else:
                        seen.add(val)


            for i in range(9):
                seen = set()
                start_row = (i // 3) * 3
                start_col = (i % 3) * 3
                for row in range(3):
                    for col in range(3):
                        val = board[start_row + row][start_col + col]
                        if val == '.':
                            continue
                        if val in seen:
                            return False
                        seen.add(val)

        return True 
                        

    
