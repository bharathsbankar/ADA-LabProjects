import time

def naive_search(text, pattern):
    """
    Naive String Matching Algorithm.
    """
    n = len(text)
    m = len(pattern)
    hits = []
    
    for i in range(n - m + 1):
        if text[i:i+m] == pattern:
            hits.append(i)
    return hits

def rabin_karp_search(text, pattern):
    """
    Rabin-Karp String Matching Algorithm.
    """
    n = len(text)
    m = len(pattern)
    d = 256 # Number of characters in the input alphabet
    q = 101 # A prime number
    hits = []
    
    if m > n:
        return hits
    
    h = 1
    p = 0 # Hash value for pattern
    t = 0 # Hash value for text
    
    # The value of h would be "pow(d, m-1)%q"
    for i in range(m-1):
        h = (h * d) % q
        
    # Calculate the hash value of pattern and first window of text
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
        
    # Slide the pattern over text one by one
    for i in range(n - m + 1):
        # Check the hash values of current window of text and pattern
        if p == t:
            # Check for characters one by one
            if text[i:i+m] == pattern:
                hits.append(i)
        
        # Calculate hash value for next window of text: Remove leading digit, add trailing digit
        if i < n - m:
            t = (d*(t - ord(text[i])*h) + ord(text[i+m])) % q
            
            # We might get negative values of t, converting it to positive
            if t < 0:
                t = t + q
                
    return hits

# Complexity Analysis & Comparison:
# ---------------------------------
# 1. Naive Approach:
#    - Time Complexity: O(N * M) in worst case (e.g., Text="AAAA...", Pattern="AAAAB").
#    - Best case: O(N)
#
# 2. Rabin-Karp Algorithm:
#    - Time Complexity: 
#      - Average and Best Case: O(N + M)
#      - Worst Case: O(N * M) (occurs with many spurious hits/hash collisions).
#    - Space Complexity: O(1)
#
# Comparison:
# Rabin-Karp is generally faster for multiple pattern search or when a good hash function minimizes collisions.
# Naive is simpler but slower for large texts with repetitive patterns.

# Sample Input:
# -------------
# Text: "ABABDABACDABABCABAB"
# Pattern: "ABABCABAB"
# Expected Output: Index found at ...

def main():
    print("--- String Matching Algorithms ---")
    
    try:
        text = input("Enter the text: ")
        pattern = input("Enter the pattern to search: ")
        
        if not pattern or not text:
            print("Text and Pattern must not be empty.")
            return

        print("\n--- Naive Search ---")
        start_time = time.time()
        naive_hits = naive_search(text, pattern)
        end_time = time.time()
        print(f"Pattern found at indices: {naive_hits}")
        print(f"Time taken: {end_time - start_time:.6f} seconds")
        
        print("\n--- Rabin-Karp Search ---")
        start_time = time.time()
        rk_hits = rabin_karp_search(text, pattern)
        end_time = time.time()
        print(f"Pattern found at indices: {rk_hits}")
        print(f"Time taken: {end_time - start_time:.6f} seconds")
        
        if naive_hits == rk_hits:
            print("\nBoth algorithms returned the same results.")
        else:
            print("\nDiscrepancy in results!")
            
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
