##GENERATE 5 2-DIGIT RANDOM NUMBERS FOR ANY GIVEN SEED

def custom_rng(seed, count=5):
    x = seed & 0xFFFFFFFFFFFFFFFF  # Ensure 64-bit seed
    results = []

    for _ in range(count):
        # XOR-Shift logic
        x ^= (x << 13) & 0xFFFFFFFFFFFFFFFF
        x ^= (x >> 7)
        x ^= (x << 17) & 0xFFFFFFFFFFFFFFFF

        # Map result to 2-digit number (10 to 99)
        rand_num = 10 + (x % 90)  # 90 numbers from 10 to 99
        results.append(rand_num)

    return results


seed_input = int(input("Enter your seed: "))
random_numbers = custom_rng(seed_input)

print("Generated 2-digit random numbers:")
for num in random_numbers:
    print(num)
