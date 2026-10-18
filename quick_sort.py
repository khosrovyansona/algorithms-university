def quick_sort(numbers):
    if len(numbers) <= 1:
        return numbers

    pivot = numbers[len(numbers) // 2]
    smaller = [x for x in numbers if x < pivot]
    equal = [x for x in numbers if x == pivot]
    larger = [x for x in numbers if x > pivot]

    return quick_sort(smaller) + equal + quick_sort(larger)


numbers = [7, 2, 9, 1, 5, 2]
print("Sorted list:", quick_sort(numbers))
