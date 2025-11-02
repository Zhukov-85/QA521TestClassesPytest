import pytest

from appSushi.classes.ClassSushi import make_sushi, SushiError, TooMuchRiceError, TooFewRiceError


def test_09_make_sushi(sushi_data):
    print(*sushi_data)
    assert make_sushi(*sushi_data[3]) == 'Ваш заказ: yamato готов.'
    with pytest.raises(SushiError):
        make_sushi(*sushi_data[0])
    with pytest.raises(TooFewRiceError):
        make_sushi(*sushi_data[1])
    with pytest.raises(TooMuchRiceError):
        make_sushi(*sushi_data[2])

