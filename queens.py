def queens(row, cols, diag1, diag2, board):
    if row == 8:
        return 1
    
    solutions = 0
    
    for col in range(8):
        if board[row][col] == '*':
            continue 
            
        # Main diagonal: row - col is constant
        # Anti-diagonal: row + col is constant
        if col in cols or (row - col) in diag1 or (row + col) in diag2:
            continue 

        # Mark the column and diagonals as occupied
        cols.add(col)
        diag1.add(row - col)
        diag2.add(row + col)

        
        solutions += queens(row + 1, cols, diag1, diag2, board)

        # BACKTRACK
        cols.remove(col)
        diag1.remove(row - col)
        diag2.remove(row + col)

    return solutions


matrix = [list(input().strip()) for _ in range(8)]

total = queens(0, set(), set(), set(), matrix)

print(total)

