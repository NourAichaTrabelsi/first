# --------------------------------------------
# 1) Snail (Spiral) Matrix Traversal
# --------------------------------------------

def snail(matrix):
    result = []
    
    while matrix:
        # Take the first row
        result += matrix.pop(0)
        
        # Take the last element of each remaining row
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        
        # Take the last row in reverse
        if matrix:
            result += matrix.pop()[::-1]
        
        # Take the first element of each remaining row (bottom to top)
        if matrix and matrix[0]:
            for row in matrix[::-1]:
                result.append(row.pop(0))
    
    return result


# --------------------------------------------
# 2) Consecutive Increasing Numbers Checker
# --------------------------------------------

def consecutive_numbers(ch):
    n = len(ch)
    
    for i in range(1, n):
        first = ch[:i]
        
        # Skip if leading zero
        if first[0] == '0':
            continue
        
        num = int(first)
        pos = i
        
        while pos < n:
            num += 1
            next_str = str(num)
            
            if not ch.startswith(next_str, pos):
                break
            
            pos += len(next_str)
        
        if pos == n:
            return True
    
    return False


# --------------------------------------------
# Testing Both Functions
# --------------------------------------------

if __name__ == "__main__":
    
    # Test Snail Matrix
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    print("Snail traversal:")
    print(snail([row[:] for row in matrix]))  # copy to avoid modifying original
    
    print("\n----------------------\n")
    
    # Test Consecutive Numbers
    tests = ["99100", "979899100101", "1235", "010203"]
    
    print("Consecutive number tests:")
    for ch in tests:
        print(f"{ch} -> {consecutive_numbers(ch)}")
