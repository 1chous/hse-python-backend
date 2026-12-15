import pytest

from controllers import operation


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (7, 8, 15),
        (0, 0, 0),
        (0, 5, 5),
        (5, 0, 5),
        (None, 2, None),
        (1, None, None),
        (None, None, None),
    ],
)
def test_operation(
    a: int | None, b: int | None, expected: int | None
) -> None:
    received = operation(a, b)
    assert received == expected
