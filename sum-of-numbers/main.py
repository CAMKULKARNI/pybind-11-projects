import example
from time import time
import random

def sum_of_numbers(nums: list) -> int:
    total = 0
    for num in nums:
        total += num
    return total


NUM_INTS = 10000

nums = [random.randint(0, NUM_INTS) for _ in range(NUM_INTS)]

print("Python sum:")
start_time = time()
result = sum_of_numbers(nums)
end_time = time()

print(f"Result: {result}")
print(f"Time: {end_time - start_time}")

print("C++ sum:")
start_time = time()
result = example.sum_of_numbers(nums)
end_time = time()

print(f"Result: {result}")
print(f"Time: {end_time - start_time}")
