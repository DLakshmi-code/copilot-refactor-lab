def bubble_sort(items):
    """Return a sorted copy of an iterable using bubble sort.

    The input is not modified. Sorting stops early if a full pass makes no
    swaps. The worst-case time complexity is O(n**2), and the function uses
    O(n) additional space for the copy.

    Args:
        items: An iterable of mutually comparable values.

    Returns:
        A list containing the values in ascending order.
    """
    # Refactored to stop each pass at the last swap position.
    result = list(items)
    n = len(result)

    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of values in an iterable.

    Args:
        numbers: An iterable of values that support multiplication.

    Returns:
        The sum of each value multiplied by itself. Returns 0 for an empty
        iterable.
    """
    # Simplified implementation.
    return sum(n * n for n in numbers)
