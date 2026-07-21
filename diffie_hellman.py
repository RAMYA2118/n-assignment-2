def run_diffie_hellman(p, a, private_a, private_b):
    print("=" * 50)
    print(f"Running Diffie-Hellman: p={p}, a={a}, Alice private(a)={private_a}, Bob private(b)={private_b}")
    
    # Validity constraints: 1 < a, b < p - 1
    if not (1 < private_a < p - 1):
        raise ValueError(f"Validity Error: Private key a={private_a} must satisfy 1 < a < p-1 ({p-1}).")
    if not (1 < private_b < p - 1):
        raise ValueError(f"Validity Error: Private key b={private_b} must satisfy 1 < b < p-1 ({p-1}).")
    
    # Compute Public Keys: A = a^a mod p, B = a^b mod p
    A = pow(a, private_a, p)
    B = pow(a, private_b, p)
    
    # Exchange public keys and compute shared secrets independently
    K_alice = pow(B, private_a, p) # K = B^a mod p
    K_bob = pow(A, private_b, p)   # K = A^b mod p
    
    print("Computed Values:")
    print(f"  Alice Public Key (A) = {A}")
    print(f"  Bob Public Key (B)   = {B}")
    print(f"  Alice Shared Secret  = {K_alice}")
    print(f"  Bob Shared Secret    = {K_bob}")
    print(f"  Keys Match?          = {K_alice == K_bob}")
    print("=" * 50 + "\n")

if __name__ == "__main__":
    # Test Case (a): Worked example (p=29, a=2, a_priv=5, b_priv=12)
    run_diffie_hellman(p=29, a=2, private_a=5, private_b=12)
    
    # Test Case (b): Additional set of values (p=23, a=5, a_priv=6, b_priv=15)
    run_diffie_hellman(p=23, a=5, private_a=6, private_b=15)
