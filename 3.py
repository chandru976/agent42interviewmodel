from decimal import Decimal
from fractions import Fraction
from numbers import Number

def add_numbers(numbers):
    # --- Input validation ---
    if numbers is None:
        raise ValueError("Input cannot be None")
    if not hasattr(numbers, "__iter__"):
        raise TypeError("Input must be an iterable")

    try:
        iterator = iter(numbers)  # supports lists, sets, tuples, generators
    except Exception as e:
        raise TypeError(f"Cannot iterate input: {e}")

    total = Decimal(0)
    count = 0

    # --- Iteration and safe addition ---
    for i, num in enumerate(iterator):
        if not isinstance(num, Number):
            raise TypeError(f"Non-numeric element at index {i}: {num}")

        # Convert all numeric types to Decimal for safe/consistent addition
        if isinstance(num, Fraction):
            num = Decimal(num.numerator) / Decimal(num.denominator)
        elif isinstance(num, float):
            num = Decimal(str(num))

        total += num
        count += 1

    if count == 0:
        raise ValueError("Input is empty")

    return total
try:
    nums = [1, 2.5, 7, 4]
    result = add_numbers(nums)
    print("Sum:", result)
except Exception as e:
    print("Error:", e)

#   Engineered addition function with:
#   - Scalability (supports any iterable + generators)
#   - Performance (single pass, O(n), low memory use)
#   - Exception Handling (non-numeric, None, empty, type conflicts)
    