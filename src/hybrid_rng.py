##################################GENERATOR######################################

import hashlib

def hybrid_rng(seed, count=10_000_000, filename="rng_output.bin"):
    x = seed & 0xFFFFFFFFFFFFFFFF  # 64-bit seed
    with open(filename, "wb") as f:
        generated = 0
        while generated < count:
            # XOR-shift
            x ^= (x << 13) & 0xFFFFFFFFFFFFFFFF
            x ^= (x >> 7)
            x ^= (x << 17) & 0xFFFFFFFFFFFFFFFF

            # SHA-256
            x_str = str(x).encode()
            hashed = hashlib.sha256(x_str).digest()  # 32 bytes

            # Map to 0–99 without bias
            for b in hashed:
                if b < 200:  # 200 is divisible by 100 exactly
                    f.write(bytes([b % 100]))
                    generated += 1
                    if generated >= count:
                        break

# Run
if __name__ == "__main__":
    seed_input = int(input("Enter seed: "))
    hybrid_rng(seed_input, count=10_000_000)
    print("Saved as rng_output.bin")
