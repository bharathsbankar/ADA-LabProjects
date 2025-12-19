import sys

def matrix_chain_order(p):
    """
    Computes the minimum number of multiplications needed to multiply a chain of matrices.
    p: List of dimensions. Matrix A_i has dimensions p[i-1] x p[i].
    Returns (m, s): m is the cost table, s is the split table for parenthesization.
    """
    n = len(p) - 1 # Number of matrices
    m = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
    s = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
    
    # l is the chain length
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            m[i][j] = float('inf')
            for k in range(i, j):
                q = m[i][k] + m[k+1][j] + p[i-1]*p[k]*p[j]
                if q < m[i][j]:
                    m[i][j] = q
                    s[i][j] = k
    return m, s

def print_optimal_parens(s, i, j):
    if i == j:
        print(f"A{i}", end="")
    else:
        print("(", end="")
        print_optimal_parens(s, i, s[i][j])
        print_optimal_parens(s, s[i][j] + 1, j)
        print(")", end="")

# Complexity Analysis:
# --------------------
# Time Complexity: O(n^3)
#   - There are O(n^2) entries in the table.
#   - Each entry takes O(n) time to compute.
# Space Complexity: O(n^2)
#   - To store the m and s tables.

# Sample Input:
# -------------
# Enter number of matrices: 4
# Enter dimensions: 10 30 5 60
# (This corresponds to Matrices: 10x30, 30x5, 5x60)
# Output:
# Minimum multiplications: 4500
# Optimal Parenthesization: ((A1(A2A3))A4) ... check result.

def main():
    print("--- Matrix Chain Multiplication ---")
    
    try:
        num_matrices = int(input("Enter number of matrices: "))
        if num_matrices < 1:
            print("Number of matrices must be at least 1.")
            return

        print(f"Enter {num_matrices + 1} dimensions (p0, p1, ..., pn):")
        # Example: if 3 matrices A1(10x30), A2(30x5), A3(5x60)
        # Dimensions are 10 30 5 60 (4 values for 3 matrices)
        
        dims_input = input().split()
        p = [int(x) for x in dims_input]
        
        if len(p) != num_matrices + 1:
            print(f"Error: Expected {num_matrices + 1} dimensions, got {len(p)}.")
            return
            
        m, s = matrix_chain_order(p)
        
        print(f"\nMinimum number of multiplications is: {m[1][num_matrices]}")
        print("Optimal Parenthesization: ", end="")
        print_optimal_parens(s, 1, num_matrices)
        print()
        
    except ValueError:
        print("Error: Invalid input. Please enter integers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
