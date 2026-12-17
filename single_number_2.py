def single_number(numbers):
    result = 0
    for bit in range(32):
        count = 0
        for number in numbers:
            count += (number >> bit) & 1

        if count % 3 == 1:
            result |= 1 << bit

    if result >= 2**31:
        result -= 2**32
    return result


numbers = [2, -7, 2, 2]
print(single_number(numbers))
