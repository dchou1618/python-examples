import pytest

from Algorithms.numerical_methods.max_points import maxPoints


@pytest.mark.parametrize(
    "points, expected",
    [
        ([], 0),
        ([[1, 1]], 1),
        ([[1, 1], [2, 2]], 2),
        ([[1, 1], [2, 2], [3, 3]], 3),
        ([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]], 4),
        ([[-1, -1], [-2, -2], [-3, -3], [0, 0]], 4),
        ([[0, 0], [0, 1], [0, 2], [1, 2]], 3),
    ],
)
def test_max_points(points, expected):
    assert maxPoints(points) == expected