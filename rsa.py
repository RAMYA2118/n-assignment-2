import sys

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def mod_inverse(e, phi):
    d_old, d_new = 0, 1
    r_old, r_new = phi, e
    while r_new != 0:
        quotient = r_old // r_new
        d_old, d_new = d_new, d_old - quotient * d_new
        r_old, r_new = r_new, r_old - quotient * r_new
    if r_old > 1:
        raise ValueError("e is not invertible")
    if d_old < 0:
        d_old = d_old + phi
    return d_old

def run_rsa(p, q, e_chosen, m):
    print("=" * 50)
    print(f"Running RSA with inputs: p={p}, q={q}, e={e_chosen}, m={m}")
    
    # Validity Constraints
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Validity Error: p and q must both be prime numbers.")
    if p == q:
        raise ValueError("Validity Error: p and q must be distinct primes (p != q).")
    
    n = p * q
    phi = (p - 1) * (q - 1)
    
    if not (0 <= m < n):
        raise ValueError(f"Validity Error: Plaintext message m={m} must satisfy 0 <= m < n={n}.")
    
    if not (1 < e_chosen < phi and gcd(e_chosen, phi) == 1):
        raise ValueError(f"Validity Error: e={e_chosen} must be coprime to phi(n)={phi} and 1 < e < phi.")
    
    # Compute unique modular inverse d
    d = mod_inverse(e_chosen, phi)
    
    # Verify d validity constraint: 0 <= d < phi and (d * e) % phi == 1
    assert 0 <= d < phi, "d must be in range 0 <= d < phi"
    assert (d * e_chosen) % phi == 1, "(d * e) mod phi must equal 1"
    
    # Encryption: c = m^e mod n
    c = pow(m, e_chosen, n)
    
    # Decryption: recovered_m = c^d mod n
    recovered_m = pow(c, d, n)
    
    print("Intermediate Values Computed:")
    print(f"  Modulus (n)        = {n}")
    print(f"  Totient (phi)      = {phi}")
    print(f"  Public Exponent(e) = {e_chosen}")
    print(f"  Private Exponent(d)= {d}")
    print(f"  Ciphertext (c)     = {c}")
    print(f"  Recovered Msg (m)  = {recovered_m}")
    print(f"  Status             = {'SUCCESS (m == recovered_m)' if m == recovered_m else 'FAILED'}")
    print("=" * 50 + "\n")

if __name__ == "__main__":
    # Test Case (a): Worked example (p=3, q=11, e=3, m=4)
    run_rsa(p=3, q=11, e_chosen=3, m=4)
    
    # Test Case (b): Additional pair of primes and message
    run_rsa(p=17, q=23, e_chosen=5, m=88)
