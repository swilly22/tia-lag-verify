from calc.core import scale


def test_scale_negative():
    assert scale(-2) == -4
