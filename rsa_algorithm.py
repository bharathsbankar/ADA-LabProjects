import random

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def multiplicative_inverse(e, phi):
    """
    Extended Euclidean Algorithm to find modular inverse.
    d * e = 1 (mod phi)
    """
    d = 0
    x1 = 0
    x2 = 1
    y1 = 1
    temp_phi = phi
    
    while e > 0:
        temp1 = temp_phi // e
        temp2 = temp_phi - temp1 * e
        temp_phi = e
        e = temp2
        
        x = x2 - temp1 * x1
        y = d - temp1 * y1
        
        x2 = x1
        x1 = x
        d = y1
        y1 = y
        
    if temp_phi == 1:
        return d + phi
    
    return None # Should not happen if e and phi are coprime

def is_prime(num):
    if num < 2: return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def generate_keypair(p, q):
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both numbers must be prime.")
    elif p == q:
        raise ValueError("p and q cannot be equal.")
        
    n = p * q
    phi = (p-1) * (q-1)
    
    # Choose an integer e such that e and phi(n) are coprime
    e = random.randrange(1, phi)
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)
        
    # Use Extended Euclid's Algorithm to generate the private key
    d = multiplicative_inverse(e, phi)
    
    # Public key is (e, n) and private key is (d, n)
    return ((e, n), (d, n))

def encrypt(pk, plaintext):
    # Unpack the key into its components
    key, n = pk
    # Convert each letter in the plaintext to numbers based on the character using a^b % m
    cipher = [(ord(char) ** key) % n for char in plaintext]
    # Return the array of bytes
    return cipher

def decrypt(pk, ciphertext):
    # Unpack the key into its components
    key, n = pk
    # Generate the plaintext based on the ciphertext and key using a^b % m
    plain = [chr((char ** key) % n) for char in ciphertext]
    # Return the array of bytes as a string
    return ''.join(plain)

# Complexity Analysis:
# --------------------
# 1. Key Generation: O(log^2 (max(p, q))) roughly.
# 2. Encryption: O(k) per character, where k is number of bits in e. Modular exponentiation.
#    Total: O(L * k) where L is message length.
# 3. Decryption: Similar to encryption, depends on bits in d.
# Security relies on the difficulty of factoring large n (p*q).

# Sample Input:
# -------------
# Enter prime number p: 61
# Enter prime number q: 53
# Enter message to encrypt: HELLO
# Output:
# Public Key: ...
# Private Key: ...
# Encrypted message: [Values...]
# Decrypted message: HELLO

def main():
    print("--- RSA Public Key Encryption ---")
    
    try:
        p = int(input("Enter a prime number (p): "))
        q = int(input("Enter another prime number (q): "))
        
        if not is_prime(p) or not is_prime(q):
            print("Error: Inputs must be prime numbers.")
            return
            
        public, private = generate_keypair(p, q)
        print(f"\nPublic Key: {public}")
        print(f"Private Key: {private}")
        
        message = input("\nEnter a message to encrypt: ")
        encrypted_msg = encrypt(public, message)
        
        print(f"Encrypted Message: {encrypted_msg}")
        
        decrypted_msg = decrypt(private, encrypted_msg)
        print(f"Decrypted Message: {decrypted_msg}")
        
        if message == decrypted_msg:
            print("\nVerification Successful: Message decrypted correctly.")
        else:
            print("\nVerification Failed!")
            
    except ValueError as ve:
         print(f"Value Error: {ve}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
