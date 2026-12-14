import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([7], [7]),
        ([1, 2, 3], [1, 2, 3]),
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 2, 1], [1, 1, 2, 3]),
    ],
)
def test_bubble_sort(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_accepts_an_iterable():
    assert bubble_sort(iter([3, 1, 2])) == [1, 2, 3]


def test_bubble_sort_does_not_modify_input():
    values = [3, 1, 2, 1]

    assert bubble_sort(values) == [1, 1, 2, 3]
    assert values == [3, 1, 2, 1]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([0, 0], 0),
        ([1.5, 2.0], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    assert sum_of_squares(n for n in [1, 2, 3]) == 14
